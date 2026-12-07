"""Render a validated UVSE mobile-launch readiness report from its JSON ledger."""

from __future__ import annotations

import argparse
import hashlib
import json
import posixpath
import re
import sys
from collections import Counter
from datetime import date
from pathlib import Path, PurePosixPath
from typing import Any


REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DATA = REPO_ROOT / "docs/status/readiness-evidence-2026-11-25.json"
SHA_PATTERN = re.compile(r"^[0-9a-f]{40}$")
ARTIFACT_DIGEST_PATTERN = re.compile(r"^sha256:[0-9a-f]{64}$")
IMPLEMENTATION_STATUSES = {"planned", "partial", "implemented", "unknown", "deferred"}
ACCEPTANCE_STATUSES = {
    "pending",
    "blocked",
    "deferred",
    "unverified",
    "local_tests_reported",
    "integration_tests_reported",
    "device_tested_partial",
    "device_accepted",
    "provider_sandbox_accepted",
    "operationally_accepted",
    "production_released",
}


class ReadinessDataError(ValueError):
    """Raised when the evidence ledger is incomplete or internally inconsistent."""


def _mapping(value: Any, label: str) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise ReadinessDataError(f"{label} must be an object")
    return value


def _list(value: Any, label: str) -> list[Any]:
    if not isinstance(value, list):
        raise ReadinessDataError(f"{label} must be a list")
    return value


def _nonempty_string(value: Any, label: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ReadinessDataError(f"{label} must be a non-empty string")
    return value.strip()


def _valid_date(value: Any, label: str) -> date:
    text = _nonempty_string(value, label)
    try:
        parsed = date.fromisoformat(text)
    except ValueError as error:
        raise ReadinessDataError(f"{label} must use YYYY-MM-DD") from error
    if parsed.isoformat() != text:
        raise ReadinessDataError(f"{label} must use YYYY-MM-DD")
    return parsed


def _unique_ids(items: list[Any], label: str) -> set[str]:
    ids: list[str] = []
    for index, item in enumerate(items):
        record = _mapping(item, f"{label}[{index}]")
        ids.append(_nonempty_string(record.get("id"), f"{label}[{index}].id"))
    if len(ids) != len(set(ids)):
        raise ReadinessDataError(f"{label} contains duplicate IDs")
    return set(ids)


def _check_evidence_refs(refs: Any, evidence_ids: set[str], label: str) -> list[str]:
    values = _list(refs, label)
    if not values:
        raise ReadinessDataError(f"{label} must contain at least one evidence ID")
    normalized = [_nonempty_string(value, f"{label}[]") for value in values]
    unknown = sorted(set(normalized) - evidence_ids)
    if unknown:
        raise ReadinessDataError(f"{label} references unknown evidence: {', '.join(unknown)}")
    return normalized


def _check_owner_repositories(owners: Any, repository_names: set[str], label: str) -> list[str]:
    values = _list(owners, label)
    if not values:
        raise ReadinessDataError(f"{label} must contain at least one repository")
    normalized = [_nonempty_string(value, f"{label}[]") for value in values]
    if len(normalized) != len(set(normalized)):
        raise ReadinessDataError(f"{label} contains duplicate repositories")
    unknown = sorted(set(normalized) - repository_names)
    if unknown:
        raise ReadinessDataError(f"{label} references unknown repositories: {', '.join(unknown)}")
    return normalized


def _validate_document_path(document: Any, repo_root: Path, label: str) -> str:
    value = _nonempty_string(document, label)
    relative = PurePosixPath(value)
    if relative.is_absolute() or ".." in relative.parts:
        raise ReadinessDataError(f"{label} must stay inside the repository")
    candidate = (repo_root / Path(*relative.parts)).resolve()
    if not candidate.is_relative_to(repo_root.resolve()):
        raise ReadinessDataError(f"{label} must stay inside the repository")
    if not candidate.is_file():
        raise ReadinessDataError(f"{label} does not exist: {value}")
    return value


def _release_manifest_identity(
    manifest_value: Any, label: str
) -> tuple[str, dict[str, str], dict[str, str], str]:
    manifest = _mapping(manifest_value, label)
    if manifest.get("schema_version") != 1:
        raise ReadinessDataError(f"{label}.schema_version must be 1")
    release_id = _nonempty_string(manifest.get("release_id"), f"{label}.release_id")
    if not isinstance(manifest.get("approvals"), list):
        raise ReadinessDataError(f"{label}.approvals must be a list")

    repositories = _list(manifest.get("repositories"), f"{label}.repositories")
    if not repositories:
        raise ReadinessDataError(f"{label}.repositories must not be empty")
    repository_shas: dict[str, str] = {}
    for index, value in enumerate(repositories):
        repository = _mapping(value, f"{label}.repositories[{index}]")
        _nonempty_string(repository.get("owner"), f"{label}.repositories[{index}].owner")
        name = _nonempty_string(repository.get("name"), f"{label}.repositories[{index}].name")
        sha = _nonempty_string(repository.get("sha"), f"{label}.repositories[{index}].sha")
        if not SHA_PATTERN.fullmatch(sha):
            raise ReadinessDataError(
                f"{label}.repositories[{index}].sha must be a full 40-character SHA"
            )
        if name in repository_shas:
            raise ReadinessDataError(f"{label}.repositories contains duplicate names")
        repository_shas[name] = sha

    artifacts = _list(manifest.get("artifacts"), f"{label}.artifacts")
    if not artifacts:
        raise ReadinessDataError(f"{label}.artifacts must not be empty")
    artifact_digests: dict[str, str] = {}
    for index, value in enumerate(artifacts):
        artifact = _mapping(value, f"{label}.artifacts[{index}]")
        name = _nonempty_string(artifact.get("name"), f"{label}.artifacts[{index}].name")
        digest = artifact.get("sha256")
        if not isinstance(digest, str) or not ARTIFACT_DIGEST_PATTERN.fullmatch(digest):
            raise ReadinessDataError(
                f"{label}.artifacts[{index}].sha256 must be a full sha256 digest"
            )
        if name in artifact_digests:
            raise ReadinessDataError(f"{label}.artifacts contains duplicate names")
        artifact_digests[name] = digest

    unsigned = {key: value for key, value in manifest.items() if key != "approvals"}
    try:
        encoded = json.dumps(
            unsigned,
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=False,
            allow_nan=False,
        ).encode("utf-8")
    except (TypeError, ValueError) as error:
        raise ReadinessDataError(f"{label} cannot be canonically encoded") from error
    digest = f"sha256:{hashlib.sha256(encoded).hexdigest()}"
    return release_id, repository_shas, artifact_digests, digest


def validate_readiness_data(data: Any, repo_root: Path) -> None:
    """Validate status, provenance and release-decision invariants in the ledger."""
    root = repo_root.resolve()
    ledger = _mapping(data, "readiness ledger")
    if ledger.get("schema_version") != 1:
        raise ReadinessDataError("schema_version must be 1")
    as_of = _valid_date(ledger.get("as_of"), "as_of")
    _nonempty_string(ledger.get("scope"), "scope")

    decision = _mapping(ledger.get("decision"), "decision")
    decision_status = decision.get("status")
    if not isinstance(decision_status, str) or decision_status not in {"GO", "NO-GO"}:
        raise ReadinessDataError("decision.status must be GO or NO-GO")
    _nonempty_string(decision.get("reason"), "decision.reason")

    repositories = _list(ledger.get("source_repositories"), "source_repositories")
    if not repositories:
        raise ReadinessDataError("source_repositories must not be empty")
    repository_names: set[str] = set()
    for index, item in enumerate(repositories):
        repository = _mapping(item, f"source_repositories[{index}]")
        name = _nonempty_string(repository.get("name"), f"source_repositories[{index}].name")
        if name in repository_names:
            raise ReadinessDataError(f"source_repositories contains duplicate name: {name}")
        repository_names.add(name)
        _nonempty_string(repository.get("branch"), f"source_repositories[{index}].branch")
        _nonempty_string(repository.get("role"), f"source_repositories[{index}].role")
        sha = _nonempty_string(repository.get("sha"), f"source_repositories[{index}].sha")
        if not SHA_PATTERN.fullmatch(sha):
            raise ReadinessDataError(f"source_repositories[{index}].sha must be a full 40-character SHA")

    evidence = _list(ledger.get("evidence"), "evidence")
    if not evidence:
        raise ReadinessDataError("evidence must not be empty")
    evidence_ids = _unique_ids(evidence, "evidence")
    evidence_by_id: dict[str, dict[str, Any]] = {}
    release_manifests: dict[str, str] = {}
    for index, item in enumerate(evidence):
        record = _mapping(item, f"evidence[{index}]")
        evidence_id = _nonempty_string(record.get("id"), f"evidence[{index}].id")
        evidence_by_id[evidence_id] = record
        evidence_date = _valid_date(record.get("date"), f"evidence[{index}].date")
        if evidence_date > as_of:
            raise ReadinessDataError(f"evidence[{index}].date must not follow readiness as_of")
        _nonempty_string(record.get("kind"), f"evidence[{index}].kind")
        _validate_document_path(record.get("document"), root, f"evidence[{index}].document")
        _nonempty_string(record.get("title"), f"evidence[{index}].title")
        _nonempty_string(record.get("summary"), f"evidence[{index}].summary")
        repository_shas = _mapping(record.get("repository_shas"), f"evidence[{index}].repository_shas")
        for repository_name, sha in repository_shas.items():
            if repository_name not in repository_names:
                raise ReadinessDataError(
                    f"evidence[{index}].repository_shas names unknown repository: {repository_name}"
                )
            if not isinstance(sha, str) or not SHA_PATTERN.fullmatch(sha):
                raise ReadinessDataError(
                    f"evidence[{index}].repository_shas[{repository_name}] must be a full 40-character SHA"
                )
        if record.get("kind") == "production_release":
            release_id = _nonempty_string(record.get("release_id"), f"evidence[{index}].release_id")
            if not repository_shas:
                raise ReadinessDataError(f"evidence[{index}].repository_shas must identify the released source")
            artifact_digests = _mapping(record.get("artifact_digests"), f"evidence[{index}].artifact_digests")
            if not artifact_digests:
                raise ReadinessDataError(f"evidence[{index}].artifact_digests must not be empty")
            for artifact_name, digest in artifact_digests.items():
                _nonempty_string(artifact_name, f"evidence[{index}].artifact_digests key")
                if not isinstance(digest, str) or not ARTIFACT_DIGEST_PATTERN.fullmatch(digest):
                    raise ReadinessDataError(
                        f"evidence[{index}].artifact_digests[{artifact_name}] must be a full sha256 digest"
                    )
            manifest_release_id, manifest_shas, manifest_artifacts, manifest_digest = (
                _release_manifest_identity(record.get("release_manifest"), f"evidence[{index}].release_manifest")
            )
            if manifest_release_id != release_id:
                raise ReadinessDataError(
                    f"evidence[{index}].release_manifest.release_id does not match release_id"
                )
            if repository_shas != manifest_shas:
                raise ReadinessDataError(
                    f"evidence[{index}].repository_shas do not match the canonical release manifest"
                )
            if artifact_digests != manifest_artifacts:
                raise ReadinessDataError(
                    f"evidence[{index}].artifact_digests do not match the canonical release manifest"
                )
            declared_digest = record.get("manifest_sha256")
            if declared_digest != manifest_digest:
                raise ReadinessDataError(
                    f"evidence[{index}].manifest_sha256 does not match the canonical release manifest"
                )
            previous_digest = release_manifests.setdefault(release_id, manifest_digest)
            if previous_digest != manifest_digest:
                raise ReadinessDataError(
                    f"production_release evidence contains conflicting manifests for release_id {release_id}"
                )
    gates = _list(ledger.get("gates"), "gates")
    if not gates:
        raise ReadinessDataError("gates must not be empty")
    gate_ids = _unique_ids(gates, "gates")
    for index, item in enumerate(gates):
        gate = _mapping(item, f"gates[{index}]")
        _nonempty_string(gate.get("name"), f"gates[{index}].name")
        _check_owner_repositories(
            gate.get("owner_repositories"), repository_names, f"gates[{index}].owner_repositories"
        )
        if not isinstance(gate.get("launch_gate"), bool):
            raise ReadinessDataError(f"gates[{index}].launch_gate must be a boolean")
        implementation = gate.get("implementation_status")
        if not isinstance(implementation, str) or implementation not in IMPLEMENTATION_STATUSES:
            allowed = ", ".join(sorted(IMPLEMENTATION_STATUSES))
            raise ReadinessDataError(f"gates[{index}].implementation_status must be one of: {allowed}")
        acceptance = gate.get("acceptance_status")
        if not isinstance(acceptance, str) or acceptance not in ACCEPTANCE_STATUSES:
            allowed = ", ".join(sorted(ACCEPTANCE_STATUSES))
            raise ReadinessDataError(f"gates[{index}].acceptance_status must be one of: {allowed}")
        _nonempty_string(gate.get("summary"), f"gates[{index}].summary")
        remaining = _list(gate.get("remaining_proof"), f"gates[{index}].remaining_proof")
        for remaining_item in remaining:
            _nonempty_string(remaining_item, f"gates[{index}].remaining_proof[]")
        _check_evidence_refs(gate.get("evidence"), evidence_ids, f"gates[{index}].evidence")

    baseline = _mapping(ledger.get("workspace_baseline"), "workspace_baseline")
    _nonempty_string(baseline.get("title"), "workspace_baseline.title")
    _nonempty_string(baseline.get("status"), "workspace_baseline.status")
    _nonempty_string(baseline.get("summary"), "workspace_baseline.summary")
    _nonempty_string(baseline.get("database_preservation"), "workspace_baseline.database_preservation")
    _check_evidence_refs(baseline.get("evidence"), evidence_ids, "workspace_baseline.evidence")

    deferred = _list(ledger.get("deferred_work"), "deferred_work")
    deferred_ids = _unique_ids(deferred, "deferred_work")
    if deferred_ids & gate_ids:
        raise ReadinessDataError("deferred_work IDs must not duplicate launch gate IDs")
    for index, item in enumerate(deferred):
        record = _mapping(item, f"deferred_work[{index}]")
        _nonempty_string(record.get("name"), f"deferred_work[{index}].name")
        _check_owner_repositories(
            record.get("owner_repositories"), repository_names, f"deferred_work[{index}].owner_repositories"
        )
        if record.get("status") != "deferred":
            raise ReadinessDataError(f"deferred_work[{index}].status must be deferred")
        _nonempty_string(record.get("summary"), f"deferred_work[{index}].summary")
        _check_evidence_refs(record.get("evidence"), evidence_ids, f"deferred_work[{index}].evidence")

    invariants = _list(ledger.get("invariants"), "invariants")
    if not invariants:
        raise ReadinessDataError("invariants must not be empty")
    for invariant in invariants:
        _nonempty_string(invariant, "invariants[]")

    if decision_status == "GO":
        _validate_go_decision(decision, gates, evidence_by_id, as_of)


def _validate_go_decision(
    decision: dict[str, Any],
    gates: list[Any],
    evidence_by_id: dict[str, dict[str, Any]],
    as_of: date,
) -> None:
    approval = _mapping(decision.get("approval"), "decision.approval")
    owner = _nonempty_string(approval.get("owner"), "decision.approval.owner")
    reviewer = _nonempty_string(
        approval.get("independent_reviewer"), "decision.approval.independent_reviewer"
    )
    if owner.casefold() == reviewer.casefold():
        raise ReadinessDataError("GO requires an independent reviewer distinct from the release owner")
    approved_at = _valid_date(approval.get("approved_at"), "decision.approval.approved_at")
    reviewed_at = _valid_date(approval.get("reviewed_at"), "decision.approval.reviewed_at")
    if approved_at > as_of or reviewed_at > as_of:
        raise ReadinessDataError("GO approval dates must not follow readiness as_of")
    release_id = _nonempty_string(approval.get("release_id"), "decision.approval.release_id")
    manifest_digest = approval.get("manifest_sha256")
    if not isinstance(manifest_digest, str) or not ARTIFACT_DIGEST_PATTERN.fullmatch(manifest_digest):
        raise ReadinessDataError("GO approval must identify the canonical release manifest digest")
    owner_evidence_id = _nonempty_string(approval.get("owner_evidence"), "decision.approval.owner_evidence")
    review_evidence_id = _nonempty_string(approval.get("review_evidence"), "decision.approval.review_evidence")
    owner_evidence = evidence_by_id.get(owner_evidence_id, {})
    review_evidence = evidence_by_id.get(review_evidence_id, {})
    if owner_evidence.get("kind") != "owner_approval":
        raise ReadinessDataError("GO requires evidence of kind owner_approval")
    if review_evidence.get("kind") != "independent_review":
        raise ReadinessDataError("GO requires evidence of kind independent_review")
    approved_by = _nonempty_string(owner_evidence.get("approved_by"), "owner approval evidence approved_by")
    reviewed_by = _nonempty_string(review_evidence.get("reviewed_by"), "independent review evidence reviewed_by")
    if approved_by.casefold() != owner.casefold():
        raise ReadinessDataError("GO owner approval evidence must name the release owner")
    if reviewed_by.casefold() != reviewer.casefold():
        raise ReadinessDataError("GO independent review evidence must name the independent reviewer")
    if owner_evidence.get("release_id") != release_id or review_evidence.get("release_id") != release_id:
        raise ReadinessDataError("GO owner approval and independent review must bind to the approved release_id")
    if (
        owner_evidence.get("manifest_sha256") != manifest_digest
        or review_evidence.get("manifest_sha256") != manifest_digest
    ):
        raise ReadinessDataError(
            "GO owner approval and independent review must bind to the canonical release manifest digest"
        )
    if date.fromisoformat(owner_evidence["date"]) > approved_at:
        raise ReadinessDataError("GO owner approval evidence date must not follow approved_at")
    if date.fromisoformat(review_evidence["date"]) > reviewed_at:
        raise ReadinessDataError("GO independent review evidence date must not follow reviewed_at")

    required_gates = [gate for gate in gates if gate["launch_gate"]]
    if not required_gates:
        raise ReadinessDataError("GO requires at least one required launch gate")
    for gate in required_gates:
        if gate["implementation_status"] != "implemented" or gate["acceptance_status"] != "production_released":
            raise ReadinessDataError(f"GO requires every launch gate to be implemented and production-released: {gate['id']}")
        if gate["remaining_proof"]:
            raise ReadinessDataError(f"GO requires no remaining proof for launch gate: {gate['id']}")
        gate_evidence = [evidence_by_id[evidence_id] for evidence_id in gate["evidence"]]
        release_evidence = [item for item in gate_evidence if item.get("kind") == "production_release"]
        if not release_evidence:
            raise ReadinessDataError(f"GO requires production_release evidence for launch gate: {gate['id']}")
        required_repositories = set(gate["owner_repositories"])
        if not any(
            item.get("release_id") == release_id
            and item.get("manifest_sha256") == manifest_digest
            and required_repositories.issubset(item["repository_shas"])
            for item in release_evidence
        ):
            raise ReadinessDataError(
                f"GO requires release_id {release_id} and canonical manifest digest with exact source SHAs "
                f"for every owner repository: {gate['id']}"
            )


def load_readiness_data(path: Path, repo_root: Path) -> dict[str, Any]:
    """Load and validate a JSON readiness ledger."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except OSError as error:
        raise ReadinessDataError(f"could not read readiness ledger: {path}") from error
    except json.JSONDecodeError as error:
        raise ReadinessDataError(f"invalid JSON at line {error.lineno}, column {error.colno}") from error
    validate_readiness_data(data, repo_root)
    return data


def _relative_document_link(document: str, report_directory: str) -> str:
    """Link to evidence from the generated report's repository-relative directory."""
    return posixpath.relpath(document, report_directory)


def _repository_sha_lines(repositories: list[dict[str, Any]]) -> list[str]:
    return [f"- {item['name']} ({item['branch']}): `{item['sha']}` — {item['role']}" for item in repositories]


def _evidence_lines(
    data: dict[str, Any], refs: list[str], markdown: bool, report_directory: str = "docs/status"
) -> list[str]:
    evidence_by_id = {item["id"]: item for item in data["evidence"]}
    lines: list[str] = []
    for evidence_id in refs:
        item = evidence_by_id[evidence_id]
        document = item["document"]
        if markdown:
            target = _relative_document_link(document, report_directory)
            lines.append(f"- [{item['title']}]({target}) ({item['date']}): {item['summary']}")
        else:
            lines.append(f"- {item['title']} ({item['date']}): {item['summary']}")
            lines.append(f"  source: {document}")
        for repository, sha in item["repository_shas"].items():
            lines.append(f"  {repository} SHA: `{sha}`" if markdown else f"  {repository} SHA: {sha}")
        if item.get("kind") == "production_release":
            release_id = item["release_id"]
            lines.append(f"  release ID: `{release_id}`" if markdown else f"  release ID: {release_id}")
            for artifact, digest in item["artifact_digests"].items():
                value = f"{artifact}: {digest}"
                lines.append(f"  artifact SHA-256: `{value}`" if markdown else f"  artifact SHA-256: {value}")
    return lines


def _evidence_ref_summary(refs: list[str]) -> str:
    return ", ".join(refs)


def _render_text(data: dict[str, Any]) -> str:
    lines = [
        "UVSE production readiness report",
        f"Evidence snapshot: {data['as_of']}",
        f"Scope: {data['scope']}",
        f"Decision: {data['decision']['status']} — {data['decision']['reason']}",
        "Report generation is not production acceptance.",
        "",
    ]
    if data["decision"]["status"] == "GO":
        approval = data["decision"]["approval"]
        lines.extend(
            [
                f"Approved release ID: {approval['release_id']}",
                f"Release owner approval: {approval['owner']} on {approval['approved_at']} (evidence {approval['owner_evidence']})",
                f"Independent review: {approval['independent_reviewer']} on {approval['reviewed_at']} (evidence {approval['review_evidence']})",
                "",
            ]
        )
    launch_gates = [gate for gate in data["gates"] if gate["launch_gate"]]
    counts = Counter(gate["acceptance_status"] for gate in launch_gates)
    released = counts.get("production_released", 0)
    lines.extend(
        [
            f"Required mobile gates: {len(launch_gates)} total; {released} production-released; {len(launch_gates) - released} open.",
            "Acceptance status counts: " + ", ".join(f"{status}={count}" for status, count in sorted(counts.items())),
            "",
            "REQUIRED MOBILE LAUNCH GATES",
        ]
    )
    for gate in launch_gates:
        lines.extend(
            [
                f"[{gate['acceptance_status'].upper()}] {gate['name']}",
                f"  implementation: {gate['implementation_status']}; acceptance: {gate['acceptance_status']}",
                f"  owners: {', '.join(gate['owner_repositories'])}",
                f"  {gate['summary']}",
            ]
        )
        if gate.get("activation_rule"):
            lines.append(f"  activation rule: {gate['activation_rule']}")
        lines.append("  remaining proof:")
        if gate["remaining_proof"]:
            lines.extend(f"    - {item}" for item in gate["remaining_proof"])
        else:
            lines.append("    - none recorded")
        lines.append(f"  evidence IDs: {_evidence_ref_summary(gate['evidence'])}")
        lines.append("")

    lines.append("DEFERRED WORK — Not counted as a mobile launch blocker")
    for item in data["deferred_work"]:
        lines.append(f"[DEFERRED] {item['name']}: {item['summary']}")
        lines.append(f"  owners: {', '.join(item['owner_repositories'])}")
        lines.append(f"  evidence IDs: {_evidence_ref_summary(item['evidence'])}")
    lines.extend(
        [
            "",
            data["workspace_baseline"]["title"],
            f"Status: {data['workspace_baseline']['status']}",
            data["workspace_baseline"]["summary"],
            f"Database preservation: {data['workspace_baseline']['database_preservation']}",
            "This environment evidence does not satisfy a product launch gate.",
            f"Evidence IDs: {_evidence_ref_summary(data['workspace_baseline']['evidence'])}",
            "",
            "EVIDENCE INDEX",
        ]
    )
    lines.extend(_evidence_lines(data, [item["id"] for item in data["evidence"]], markdown=False))
    lines.extend(["", "NON-NEGOTIABLE POLICY NOTES"])
    lines.extend(f"- {item}" for item in data["invariants"])
    lines.extend(["", "SOURCE REPOSITORY BASELINE"])
    lines.extend(_repository_sha_lines(data["source_repositories"]))
    return "\n".join(lines).rstrip() + "\n"


def _render_markdown(data: dict[str, Any], report_directory: str) -> str:
    launch_gates = [gate for gate in data["gates"] if gate["launch_gate"]]
    counts = Counter(gate["acceptance_status"] for gate in launch_gates)
    lines = [
        "# UVSE production readiness report",
        "",
        f"**Evidence snapshot:** {data['as_of']}  ",
        f"**Scope:** {data['scope']}  ",
        f"**Decision:** {data['decision']['status']} — {data['decision']['reason']}",
        "",
        "> Report generation is not production acceptance. This report repeats cited evidence; it does not execute acceptance tests or grant release approval.",
        "",
    ]
    if data["decision"]["status"] == "GO":
        approval = data["decision"]["approval"]
        lines.extend(
            [
                f"**Approved release ID:** `{approval['release_id']}`  ",
                f"**Release owner approval:** {approval['owner']} on {approval['approved_at']} (evidence `{approval['owner_evidence']}`)  ",
                f"**Independent review:** {approval['independent_reviewer']} on {approval['reviewed_at']} (evidence `{approval['review_evidence']}`)",
                "",
            ]
        )
    lines.extend(
        [
            "## Required mobile launch gates",
            "",
            f"{len(launch_gates)} required gates; {counts.get('production_released', 0)} production-released; {len(launch_gates) - counts.get('production_released', 0)} remain open.",
            "",
            "| Gate | Implementation | Acceptance | Owner repositories | Evidence IDs |",
            "| --- | --- | --- | --- | --- |",
        ]
    )
    for gate in launch_gates:
        lines.append(
            f"| {gate['name']} | {gate['implementation_status']} | **{gate['acceptance_status']}** | {', '.join(gate['owner_repositories'])} | {', '.join(gate['evidence'])} |"
        )
    for gate in launch_gates:
        lines.extend(["", f"### {gate['name']}", "", gate["summary"], ""])
        if gate.get("activation_rule"):
            lines.extend([f"**Activation rule:** {gate['activation_rule']}", ""])
        lines.append("Remaining proof:")
        if gate["remaining_proof"]:
            lines.extend(f"- {item}" for item in gate["remaining_proof"])
        else:
            lines.append("- None recorded")
        lines.extend(["", f"Evidence IDs: {_evidence_ref_summary(gate['evidence'])}"])

    lines.extend(["", "## Deferred work", "", "Not counted as a mobile launch blocker.", ""])
    for item in data["deferred_work"]:
        lines.extend(
            [
                f"### {item['name']} — DEFERRED",
                "",
                item["summary"],
                "",
                f"**Owner repositories:** {', '.join(item['owner_repositories'])}",
                "",
            ]
        )
        lines.extend([f"Evidence IDs: {_evidence_ref_summary(item['evidence'])}", ""])

    baseline = data["workspace_baseline"]
    lines.extend(
        [
            "",
            f"## {baseline['title']}",
            "",
            f"**Status:** {baseline['status']}",
            "",
            baseline["summary"],
            "",
            f"**Database preservation:** {baseline['database_preservation']}",
            "",
            "This environment evidence does not satisfy a product launch gate.",
            "",
            f"Evidence IDs: {_evidence_ref_summary(baseline['evidence'])}",
            "",
            "## Evidence index",
            "",
        ]
    )
    lines.extend(
        _evidence_lines(
            data,
            [item["id"] for item in data["evidence"]],
            markdown=True,
            report_directory=report_directory,
        )
    )
    lines.extend(["", "## Policy invariants", ""])
    lines.extend(f"- {item}" for item in data["invariants"])
    lines.extend(["", "## Source repository baseline", ""])
    lines.extend(_repository_sha_lines(data["source_repositories"]))
    return "\n".join(lines).rstrip() + "\n"


def render_report(
    data: dict[str, Any],
    output_format: str,
    repo_root: Path = REPO_ROOT,
    output_path: Path | None = None,
) -> str:
    """Render the validated ledger as plain text or Markdown."""
    if output_format == "text":
        return _render_text(data)
    if output_format == "markdown":
        if output_path is None:
            report_directory = "docs/status"
        else:
            resolved_root = repo_root.resolve()
            resolved_parent = output_path.resolve(strict=False).parent
            try:
                report_directory = resolved_parent.relative_to(resolved_root).as_posix() or "."
            except ValueError as error:
                raise ReadinessDataError(
                    "Markdown output must stay inside --repo-root so evidence links resolve"
                ) from error
        return _render_markdown(data, report_directory)
    raise ReadinessDataError("format must be text or markdown")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data", type=Path, default=DEFAULT_DATA, help="JSON evidence ledger")
    parser.add_argument("--repo-root", type=Path, default=REPO_ROOT, help="root for evidence document paths")
    parser.add_argument("--format", choices=("text", "markdown"), default="text")
    parser.add_argument(
        "--output",
        type=Path,
        help="write report to a file instead of stdout (Markdown output must stay inside --repo-root)",
    )
    args = parser.parse_args(argv)
    try:
        data = load_readiness_data(args.data, args.repo_root)
        report = render_report(data, args.format, args.repo_root, args.output)
    except ReadinessDataError as error:
        print(f"readiness report error: {error}", file=sys.stderr)
        return 2
    if args.output:
        try:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(report, encoding="utf-8")
        except OSError as error:
            print(f"readiness report error: could not write output: {args.output}", file=sys.stderr)
            return 2
        print(f"Readiness report written to {args.output}")
        return 0
    print(report, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
