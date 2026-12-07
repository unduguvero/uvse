from __future__ import annotations

import copy
import hashlib
import json
import sys
import tempfile
import unittest
from pathlib import Path


sys.path.insert(0, str(Path(__file__).resolve().parent))
from readiness_report import (  # noqa: E402
    ReadinessDataError,
    load_readiness_data,
    render_report,
    validate_readiness_data,
)


REPO_ROOT = Path(__file__).resolve().parents[2]
DEFAULT_DATA = REPO_ROOT / "docs/status/readiness-evidence-2026-11-25.json"


def minimal_ledger(root: Path) -> dict[str, object]:
    source = root / "docs" / "source.md"
    source.parent.mkdir(parents=True, exist_ok=True)
    source.write_text("# Evidence\n", encoding="utf-8")
    return {
        "schema_version": 1,
        "as_of": "2026-11-25",
        "scope": "Client and Admin mobile first release",
        "decision": {
            "status": "NO-GO",
            "reason": "Required launch evidence is incomplete.",
            "approval": None,
        },
        "source_repositories": [
            {"name": "uvse", "branch": "main", "sha": "a" * 40, "role": "coordination"}
        ],
        "evidence": [
            {
                "id": "baseline",
                "date": "2026-11-25",
                "kind": "report",
                "title": "Baseline evidence",
                "document": "docs/source.md",
                "summary": "A dated report reference.",
                "repository_shas": {"uvse": "a" * 40},
            }
        ],
        "gates": [
            {
                "id": "onboarding",
                "name": "Client/Admin onboarding",
                "launch_gate": True,
                "owner_repositories": ["uvse"],
                "implementation_status": "partial",
                "acceptance_status": "pending",
                "summary": "The complete journey is not accepted.",
                "remaining_proof": ["Complete the owner-approved end-to-end journey."],
                "evidence": ["baseline"],
            }
        ],
        "workspace_baseline": {
            "title": "Workspace evidence",
            "status": "reported",
            "summary": "Workspace checks are separate from product acceptance.",
            "database_preservation": "Read-only inspection only.",
            "evidence": ["baseline"],
        },
        "deferred_work": [
            {
                "id": "web-parity",
                "name": "Web parity",
                "status": "deferred",
                "owner_repositories": ["uvse"],
                "summary": "Outside mobile scope.",
                "evidence": ["baseline"],
            }
        ],
        "invariants": ["KYC remains optional during activation."],
    }


def add_evidence(data: dict[str, object], root: Path, evidence_id: str, kind: str) -> None:
    evidence = data["evidence"]
    assert isinstance(evidence, list)
    evidence.append(
        {
            "id": evidence_id,
            "date": "2026-11-25",
            "kind": kind,
            "title": f"Evidence for {kind}",
            "document": "docs/source.md",
            "summary": f"Evidence for {kind}.",
            "repository_shas": {},
        }
    )


def manifest_digest(manifest: dict[str, object]) -> str:
    unsigned = {key: value for key, value in manifest.items() if key != "approvals"}
    encoded = json.dumps(
        unsigned,
        sort_keys=True,
        separators=(",", ":"),
        ensure_ascii=False,
        allow_nan=False,
    ).encode("utf-8")
    return "sha256:" + hashlib.sha256(encoded).hexdigest()


def go_ledger(root: Path) -> dict[str, object]:
    data = minimal_ledger(root)
    release_id = "uvse-mobile-release-2026-11-25.1"
    release_manifest: dict[str, object] = {
        "schema_version": 1,
        "workspace": "uvse",
        "release_id": release_id,
        "repositories": [{"owner": "unduguvero", "name": "uvse", "sha": "a" * 40}],
        "artifacts": [{"name": "client-release", "sha256": "sha256:" + "b" * 64}],
        "approvals": [],
    }
    release_manifest_sha256 = manifest_digest(release_manifest)
    add_evidence(data, root, "owner-proof", "owner_approval")
    add_evidence(data, root, "review-proof", "independent_review")
    add_evidence(data, root, "release-proof", "production_release")
    evidence = data["evidence"]
    assert isinstance(evidence, list)
    for item in evidence:
        if item["id"] == "owner-proof":
            item["approved_by"] = "Release owner"
            item["release_id"] = release_id
            item["manifest_sha256"] = release_manifest_sha256
        elif item["id"] == "review-proof":
            item["reviewed_by"] = "External reviewer"
            item["release_id"] = release_id
            item["manifest_sha256"] = release_manifest_sha256
        elif item["id"] == "release-proof":
            item["release_id"] = release_id
            item["repository_shas"] = {"uvse": "a" * 40}
            item["artifact_digests"] = {"client-release": "sha256:" + "b" * 64}
            item["release_manifest"] = release_manifest
            item["manifest_sha256"] = release_manifest_sha256
    data["gates"][0]["implementation_status"] = "implemented"  # type: ignore[index]
    data["gates"][0]["acceptance_status"] = "production_released"  # type: ignore[index]
    data["gates"][0]["remaining_proof"] = []  # type: ignore[index]
    data["gates"][0]["evidence"].append("release-proof")  # type: ignore[index]
    data["decision"] = {
        "status": "GO",
        "reason": "Approved",
        "approval": {
            "owner": "Release owner",
            "approved_at": "2026-11-25",
            "owner_evidence": "owner-proof",
            "independent_reviewer": "External reviewer",
            "reviewed_at": "2026-11-25",
            "review_evidence": "review-proof",
            "release_id": release_id,
            "manifest_sha256": release_manifest_sha256,
        },
    }
    return data


class ReadinessReportTests(unittest.TestCase):
    def test_default_evidence_ledger_loads(self) -> None:
        data = load_readiness_data(DEFAULT_DATA, REPO_ROOT)
        self.assertEqual(data["decision"]["status"], "NO-GO")

    def test_non_string_decision_status_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = minimal_ledger(root)
            data["decision"]["status"] = []  # type: ignore[index]
            with self.assertRaises(ReadinessDataError):
                validate_readiness_data(data, root)

    def test_evidence_dated_after_snapshot_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = minimal_ledger(root)
            data["evidence"][0]["date"] = "2026-11-26"  # type: ignore[index]
            with self.assertRaises(ReadinessDataError):
                validate_readiness_data(data, root)

    def test_default_text_report_preserves_no_go(self) -> None:
        data = load_readiness_data(DEFAULT_DATA, REPO_ROOT)
        self.assertIn("Decision: NO-GO", render_report(data, "text"))

    def test_text_report_distinguishes_generation_from_acceptance(self) -> None:
        data = load_readiness_data(DEFAULT_DATA, REPO_ROOT)
        report = render_report(data, "text").lower()
        self.assertIn("report generation is not production acceptance", report)

    def test_text_report_lists_pending_blocked_deferred_and_unverified(self) -> None:
        data = load_readiness_data(DEFAULT_DATA, REPO_ROOT)
        report = render_report(data, "text")
        for status in ("pending", "blocked", "deferred", "unverified"):
            with self.subTest(status=status):
                self.assertIn(status.upper(), report)

    def test_text_report_keeps_web_outside_mobile_launch_gates(self) -> None:
        data = load_readiness_data(DEFAULT_DATA, REPO_ROOT)
        report = render_report(data, "text")
        self.assertIn("Web Admin/Client parity", report)
        self.assertIn("DEFERRED", report)
        self.assertIn("Not counted as a mobile launch blocker", report)

    def test_text_report_keeps_kyc_optional_for_activation(self) -> None:
        data = load_readiness_data(DEFAULT_DATA, REPO_ROOT)
        report = render_report(data, "text")
        self.assertIn("KYC remains optional during account activation", report)

    def test_text_report_separates_migration_from_product_acceptance(self) -> None:
        data = load_readiness_data(DEFAULT_DATA, REPO_ROOT)
        report = render_report(data, "text")
        self.assertIn("Workspace migration evidence (not product acceptance)", report)
        self.assertIn("uvse_e2e", report)

    def test_workspace_migration_evidence_is_not_attached_to_product_gates(self) -> None:
        data = load_readiness_data(DEFAULT_DATA, REPO_ROOT)
        for gate in data["gates"]:
            self.assertNotIn("workspace-migration", gate["evidence"])
        self.assertIn("workspace-migration", data["workspace_baseline"]["evidence"])

    def test_text_report_includes_exact_source_sha(self) -> None:
        data = load_readiness_data(DEFAULT_DATA, REPO_ROOT)
        report = render_report(data, "text")
        self.assertIn("2315ea58dc5dbc41caeea64e4bb89eedf16972b6", report)

    def test_text_report_includes_gate_owner_repositories(self) -> None:
        data = load_readiness_data(DEFAULT_DATA, REPO_ROOT)
        self.assertIn("owners: uvse-api, uvse-mobile", render_report(data, "text"))

    def test_markdown_report_renders_gate_table_and_evidence_links(self) -> None:
        data = load_readiness_data(DEFAULT_DATA, REPO_ROOT)
        report = render_report(data, "markdown")
        self.assertIn("| Gate |", report)
        self.assertIn("[workspace migration completion report]", report)

    def test_invalid_acceptance_status_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = minimal_ledger(root)
            data["gates"][0]["acceptance_status"] = "looks-good"  # type: ignore[index]
            with self.assertRaises(ReadinessDataError):
                validate_readiness_data(data, root)

    def test_invalid_implementation_status_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = minimal_ledger(root)
            data["gates"][0]["implementation_status"] = "done-ish"  # type: ignore[index]
            with self.assertRaises(ReadinessDataError):
                validate_readiness_data(data, root)

    def test_non_string_implementation_status_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = minimal_ledger(root)
            data["gates"][0]["implementation_status"] = {}  # type: ignore[index]
            with self.assertRaises(ReadinessDataError):
                validate_readiness_data(data, root)

    def test_non_string_acceptance_status_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = minimal_ledger(root)
            data["gates"][0]["acceptance_status"] = []  # type: ignore[index]
            with self.assertRaises(ReadinessDataError):
                validate_readiness_data(data, root)

    def test_unknown_gate_evidence_reference_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = minimal_ledger(root)
            data["gates"][0]["evidence"] = ["missing"]  # type: ignore[index]
            with self.assertRaises(ReadinessDataError):
                validate_readiness_data(data, root)

    def test_gate_requires_owner_repositories(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = minimal_ledger(root)
            del data["gates"][0]["owner_repositories"]  # type: ignore[index]
            with self.assertRaises(ReadinessDataError):
                validate_readiness_data(data, root)

    def test_gate_rejects_unknown_owner_repository(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = minimal_ledger(root)
            data["gates"][0]["owner_repositories"] = ["not-a-repository"]  # type: ignore[index]
            with self.assertRaises(ReadinessDataError):
                validate_readiness_data(data, root)

    def test_missing_evidence_document_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = minimal_ledger(root)
            data["evidence"][0]["document"] = "docs/missing.md"  # type: ignore[index]
            with self.assertRaises(ReadinessDataError):
                validate_readiness_data(data, root)

    def test_duplicate_evidence_ids_are_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = minimal_ledger(root)
            data["evidence"].append(copy.deepcopy(data["evidence"][0]))  # type: ignore[index]
            with self.assertRaises(ReadinessDataError):
                validate_readiness_data(data, root)

    def test_duplicate_gate_ids_are_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = minimal_ledger(root)
            data["gates"].append(copy.deepcopy(data["gates"][0]))  # type: ignore[index]
            with self.assertRaises(ReadinessDataError):
                validate_readiness_data(data, root)

    def test_malformed_repository_sha_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = minimal_ledger(root)
            data["source_repositories"][0]["sha"] = "short"  # type: ignore[index]
            with self.assertRaises(ReadinessDataError):
                validate_readiness_data(data, root)

    def test_go_without_owner_approval_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = minimal_ledger(root)
            data["decision"] = {"status": "GO", "reason": "Approved", "approval": None}
            with self.assertRaises(ReadinessDataError):
                validate_readiness_data(data, root)

    def test_go_without_independent_review_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = minimal_ledger(root)
            add_evidence(data, root, "owner-proof", "owner_approval")
            data["decision"] = {
                "status": "GO",
                "reason": "Approved",
                "approval": {
                    "owner": "Release owner",
                    "approved_at": "2026-11-25",
                    "owner_evidence": "owner-proof",
                },
            }
            with self.assertRaises(ReadinessDataError):
                validate_readiness_data(data, root)

    def test_go_with_incomplete_required_gate_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = go_ledger(root)
            data["gates"][0]["implementation_status"] = "partial"  # type: ignore[index]
            with self.assertRaises(ReadinessDataError):
                validate_readiness_data(data, root)

    def test_go_requires_released_gates_and_distinct_approvers(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = go_ledger(root)
            validate_readiness_data(data, root)
            for output_format in ("text", "markdown"):
                report = render_report(data, output_format)
                self.assertIn("uvse-mobile-release-2026-11-25.1", report)
                self.assertIn("sha256:" + "b" * 64, report)
                self.assertIn("Release owner", report)
                self.assertIn("External reviewer", report)
            data["decision"]["approval"]["independent_reviewer"] = "Release owner"  # type: ignore[index]
            with self.assertRaises(ReadinessDataError):
                validate_readiness_data(data, root)

    def test_go_requires_release_identity_in_approval(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = go_ledger(root)
            del data["decision"]["approval"]["release_id"]  # type: ignore[index]
            with self.assertRaises(ReadinessDataError):
                validate_readiness_data(data, root)

    def test_go_release_evidence_requires_exact_owner_repository_shas(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = go_ledger(root)
            release = next(item for item in data["evidence"] if item["id"] == "release-proof")  # type: ignore[union-attr]
            release["repository_shas"] = {}
            with self.assertRaises(ReadinessDataError):
                validate_readiness_data(data, root)

    def test_go_release_evidence_requires_an_artifact_digest(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = go_ledger(root)
            release = next(item for item in data["evidence"] if item["id"] == "release-proof")  # type: ignore[union-attr]
            release["artifact_digests"] = {}
            with self.assertRaises(ReadinessDataError):
                validate_readiness_data(data, root)

    def test_go_release_evidence_rejects_malformed_artifact_digest(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = go_ledger(root)
            release = next(item for item in data["evidence"] if item["id"] == "release-proof")  # type: ignore[union-attr]
            release["artifact_digests"] = {"client-release": "not-a-digest"}
            with self.assertRaises(ReadinessDataError):
                validate_readiness_data(data, root)

    def test_go_release_evidence_must_match_approved_release_identity(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = go_ledger(root)
            release = next(item for item in data["evidence"] if item["id"] == "release-proof")  # type: ignore[union-attr]
            release["release_id"] = "different-release"
            with self.assertRaises(ReadinessDataError):
                validate_readiness_data(data, root)

    def test_go_rejects_manifest_digest_substitution(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = go_ledger(root)
            release = next(item for item in data["evidence"] if item["id"] == "release-proof")  # type: ignore[union-attr]
            release["release_manifest"]["repositories"][0]["sha"] = "c" * 40
            release["repository_shas"] = {"uvse": "c" * 40}
            with self.assertRaisesRegex(ReadinessDataError, "manifest_sha256"):
                validate_readiness_data(data, root)

    def test_go_requires_owner_and_reviewer_to_bind_the_manifest_digest(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = go_ledger(root)
            data["decision"]["approval"]["manifest_sha256"] = "sha256:" + "c" * 64  # type: ignore[index]
            with self.assertRaisesRegex(ReadinessDataError, "canonical release manifest digest"):
                validate_readiness_data(data, root)

    def test_same_release_id_rejects_conflicting_canonical_manifests(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = go_ledger(root)
            release = next(item for item in data["evidence"] if item["id"] == "release-proof")  # type: ignore[union-attr]
            conflicting = copy.deepcopy(release)
            conflicting["id"] = "release-proof-conflicting"
            conflicting["release_manifest"]["repositories"][0]["sha"] = "c" * 40
            conflicting["release_manifest"]["artifacts"][0]["sha256"] = "sha256:" + "d" * 64
            conflicting["repository_shas"] = {"uvse": "c" * 40}
            conflicting["artifact_digests"] = {"client-release": "sha256:" + "d" * 64}
            conflicting["manifest_sha256"] = manifest_digest(conflicting["release_manifest"])
            data["evidence"].append(conflicting)  # type: ignore[union-attr]
            data["gates"][0]["evidence"].append("release-proof-conflicting")  # type: ignore[index]
            with self.assertRaisesRegex(ReadinessDataError, "conflicting manifests"):
                validate_readiness_data(data, root)

    def test_go_approval_evidence_must_name_the_approver_and_release(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = go_ledger(root)
            owner_proof = next(item for item in data["evidence"] if item["id"] == "owner-proof")  # type: ignore[union-attr]
            owner_proof["approved_by"] = "Someone else"
            with self.assertRaises(ReadinessDataError):
                validate_readiness_data(data, root)

    def test_go_review_evidence_must_name_the_reviewer_and_release(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = go_ledger(root)
            review_proof = next(item for item in data["evidence"] if item["id"] == "review-proof")  # type: ignore[union-attr]
            review_proof["release_id"] = "different-release"
            with self.assertRaises(ReadinessDataError):
                validate_readiness_data(data, root)

    def test_go_review_evidence_must_name_the_independent_reviewer(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = go_ledger(root)
            review_proof = next(item for item in data["evidence"] if item["id"] == "review-proof")  # type: ignore[union-attr]
            review_proof["reviewed_by"] = "Release owner"
            with self.assertRaises(ReadinessDataError):
                validate_readiness_data(data, root)

    def test_go_approval_dates_cannot_follow_evidence_snapshot(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = go_ledger(root)
            data["decision"]["approval"]["reviewed_at"] = "2026-11-26"  # type: ignore[index]
            with self.assertRaises(ReadinessDataError):
                validate_readiness_data(data, root)

    def test_go_approval_evidence_date_cannot_follow_approval_date(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = go_ledger(root)
            data["decision"]["approval"]["approved_at"] = "2026-11-24"  # type: ignore[index]
            with self.assertRaises(ReadinessDataError):
                validate_readiness_data(data, root)

    def test_cli_writes_requested_report_format_to_output_file(self) -> None:
        from readiness_report import main

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = minimal_ledger(root)
            ledger_path = root / "ledger.json"
            ledger_path.write_text(json.dumps(data), encoding="utf-8")
            output_path = root / "reports" / "report.md"
            result = main(
                [
                    "--data",
                    str(ledger_path),
                    "--repo-root",
                    str(root),
                    "--format",
                    "markdown",
                    "--output",
                    str(output_path),
                ]
            )
            self.assertEqual(result, 0)
            report = output_path.read_text(encoding="utf-8")
            self.assertIn("| Gate |", report)
            self.assertIn("../docs/source.md", report)
            self.assertTrue((output_path.parent / "../docs/source.md").resolve().is_file())

    def test_cli_rejects_markdown_output_outside_repository_root(self) -> None:
        from readiness_report import main

        with tempfile.TemporaryDirectory() as repo_temporary, tempfile.TemporaryDirectory() as output_temporary:
            root = Path(repo_temporary)
            data = minimal_ledger(root)
            ledger_path = root / "ledger.json"
            ledger_path.write_text(json.dumps(data), encoding="utf-8")
            output_path = Path(output_temporary) / "report.md"
            result = main(
                [
                    "--data",
                    str(ledger_path),
                    "--repo-root",
                    str(root),
                    "--format",
                    "markdown",
                    "--output",
                    str(output_path),
                ]
            )
            self.assertEqual(result, 2)
            self.assertFalse(output_path.exists())


if __name__ == "__main__":
    unittest.main()
