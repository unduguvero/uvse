from __future__ import annotations

import copy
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


class ReadinessReportTests(unittest.TestCase):
    def test_default_evidence_ledger_loads(self) -> None:
        data = load_readiness_data(DEFAULT_DATA, REPO_ROOT)
        self.assertEqual(data["decision"]["status"], "NO-GO")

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
            data = minimal_ledger(root)
            add_evidence(data, root, "owner-proof", "owner_approval")
            add_evidence(data, root, "review-proof", "independent_review")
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
                },
            }
            with self.assertRaises(ReadinessDataError):
                validate_readiness_data(data, root)

    def test_go_requires_released_gates_and_distinct_approvers(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = minimal_ledger(root)
            add_evidence(data, root, "owner-proof", "owner_approval")
            add_evidence(data, root, "review-proof", "independent_review")
            add_evidence(data, root, "release-proof", "production_release")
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
                },
            }
            validate_readiness_data(data, root)
            data["decision"]["approval"]["independent_reviewer"] = "Release owner"  # type: ignore[index]
            with self.assertRaises(ReadinessDataError):
                validate_readiness_data(data, root)

    def test_cli_writes_requested_report_format_to_output_file(self) -> None:
        from readiness_report import main

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            data = minimal_ledger(root)
            ledger_path = root / "ledger.json"
            ledger_path.write_text(json.dumps(data), encoding="utf-8")
            output_path = root / "report.md"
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
            self.assertIn("| Gate |", output_path.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
