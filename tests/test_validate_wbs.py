import tempfile
import unittest
from pathlib import Path
import yaml
from tools.validate_wbs import validate

SECTIONS = "目的 作業内容 入力 成果物 完了条件 完了にしてはいけない条件 確認結果 証跡".split()

def write_task(root, ident="WBS-001-01000", **overrides):
    meta = {"id": ident, "title": "テスト", "type": "task", "status": "incomplete", "actor": "codex", "parent": None, "depends_on": [], "specs": [], "related_files": [], "outputs": [], "blocked_by": [], "source_wbs": [], "evidence_required": True, "updated": "2026-08-01"}
    meta.update(overrides); body = "\n\n".join(f"# {section}\n\n本文" for section in SECTIONS)
    path = Path(root) / f"{ident}.md"; path.write_text(f"---\n{yaml.safe_dump(meta, allow_unicode=True, sort_keys=False)}---\n\n{body}\n", encoding="utf-8"); return path

def write_group(root, ident="WBS-001-01000", **overrides):
    meta = {"id": ident, "title": "テスト", "type": "group", "status": "incomplete", "actor": "none", "parent": None, "depends_on": [], "specs": [], "related_files": [], "outputs": [], "blocked_by": [], "source_wbs": [], "evidence_required": True, "updated": "2026-08-01"}
    meta.update(overrides)
    path = Path(root) / f"{ident}.md"
    path.write_text(f"---\n{yaml.safe_dump(meta, allow_unicode=True, sort_keys=False)}---\n\n# 概要\n\n概要\n\n# 配下の作業\n\n作業\n", encoding="utf-8")
    return path

class ValidateWbsTest(unittest.TestCase):
    def check_error(self, **overrides):
        with tempfile.TemporaryDirectory() as d:
            write_task(d, **overrides); _, issues = validate(d, Path(d)); self.assertTrue(any(x[0] == "error" for x in issues), overrides)
    def test_current_wbs_is_valid(self):
        data, issues = validate()
        task_files = list((Path(__file__).resolve().parents[1] / "wbs/tasks").glob("*.md"))
        self.assertEqual(len(task_files), len(data))
        self.assertFalse([x for x in issues if x[0] == "error"])
    def test_short_id_and_bad_filename(self): self.check_error(ident="01003")
    def test_duplicate_id(self):
        with tempfile.TemporaryDirectory() as d:
            write_task(d); Path(d, "duplicate.md").write_text(Path(d, "WBS-001-01000.md").read_text()); _, issues=validate(d, Path(d)); self.assertTrue(any("ID重複" in x[3] for x in issues))
    def test_missing_parent_self_parent_and_missing_dependency(self):
        self.check_error(parent="WBS-001-09999"); self.check_error(parent="WBS-001-01000"); self.check_error(depends_on=["WBS-001-09999"])
    def test_parent_cycle(self):
        with tempfile.TemporaryDirectory() as d:
            write_task(d, ident="WBS-001-01000", parent="WBS-001-01001")
            write_task(d, ident="WBS-001-01001", parent="WBS-001-01000")
            _, issues = validate(d, Path(d))
            self.assertTrue(any(item[0] == "error" and "親循環" in item[3] for item in issues))
    def test_dependency_self_and_cycle(self):
        self.check_error(depends_on=["WBS-001-01000"])
        with tempfile.TemporaryDirectory() as d:
            write_task(d, depends_on=["WBS-001-01001"]); write_task(d, ident="WBS-001-01001", depends_on=["WBS-001-01000"]); _, issues=validate(d, Path(d)); self.assertTrue(any("依存循環" in x[3] for x in issues))
    def test_invalid_fields_and_sections(self):
        self.check_error(status="bad"); self.check_error(actor="bad"); self.check_error(type="bad"); self.check_error(depends_on="bad"); self.check_error(evidence_required="yes"); self.check_error(updated="2026/08/01")
        with tempfile.TemporaryDirectory() as d:
            p=write_task(d); p.write_text(p.read_text().replace("# 証跡", "# 欠落")); _, issues=validate(d, Path(d)); self.assertTrue(any("必須セクション不足" in x[3] for x in issues))
    def test_paths_and_source_separation(self):
        self.check_error(specs=["missing.md"]); self.check_error(related_files=["missing.md"]); self.check_error(source_wbs=["WBS-002-01000"], parent="WBS-002-01000"); self.check_error(source_wbs=["WBS-002-01000"], depends_on=["WBS-002-01000"])
    def test_missing_historical_generated_roms_are_allowed_only_for_completed_evidenced_wbs(self):
        refs = [
            "build/generated-candidates/candidate_01/candidate_01.gb",
            "build/generated-candidates/candidate_02/candidate_02.gb",
            "build/generated-candidates/candidate_03/candidate_03.gb",
        ]
        with tempfile.TemporaryDirectory() as d:
            evidence = Path(d) / "docs/generated-song-candidates.md"
            evidence.parent.mkdir(parents=True)
            evidence.write_text("seed, ROM SHA-256 and Human SameBoy results\n", encoding="utf-8")
            write_task(d, ident="WBS-001-01594", status="complete", specs=["docs/generated-song-candidates.md"], related_files=refs)
            _, issues = validate(d, Path(d))
            self.assertFalse([item for item in issues if item[0] == "error"])

    def test_historical_generated_rom_exception_does_not_allow_other_missing_build_files(self):
        with tempfile.TemporaryDirectory() as d:
            evidence = Path(d) / "docs/generated-song-candidates.md"
            evidence.parent.mkdir(parents=True)
            evidence.write_text("evidence\n", encoding="utf-8")
            write_task(d, ident="WBS-001-01594", status="complete", specs=["docs/generated-song-candidates.md"], related_files=["build/other/missing.gb"])
            _, issues = validate(d, Path(d))
            self.assertTrue(any(item[0] == "error" and "build/other/missing.gb" in item[3] for item in issues))

    def test_historical_generated_rom_exception_does_not_apply_to_other_wbs_or_incomplete_item(self):
        ref = "build/generated-candidates/candidate_01/candidate_01.gb"
        with tempfile.TemporaryDirectory() as d:
            evidence = Path(d) / "docs/generated-song-candidates.md"
            evidence.parent.mkdir(parents=True)
            evidence.write_text("evidence\n", encoding="utf-8")
            write_task(d, ident="WBS-001-01000", status="complete", specs=["docs/generated-song-candidates.md"], related_files=[ref])
            _, issues = validate(d, Path(d))
            self.assertTrue(any(item[0] == "error" and ref in item[3] for item in issues))
        with tempfile.TemporaryDirectory() as d:
            evidence = Path(d) / "docs/generated-song-candidates.md"
            evidence.parent.mkdir(parents=True)
            evidence.write_text("evidence\n", encoding="utf-8")
            write_task(d, ident="WBS-001-01594", status="complete", related_files=[ref])
            _, issues = validate(d, Path(d))
            self.assertTrue(any(item[0] == "error" and ref in item[3] for item in issues))
        with tempfile.TemporaryDirectory() as d:
            evidence = Path(d) / "docs/generated-song-candidates.md"
            evidence.parent.mkdir(parents=True)
            evidence.write_text("evidence\n", encoding="utf-8")
            write_task(d, ident="WBS-001-01594", status="incomplete", specs=["docs/generated-song-candidates.md"], related_files=[ref])
            _, issues = validate(d, Path(d))
            self.assertTrue(any(item[0] == "error" and ref in item[3] for item in issues))
    def test_missing_optional_local_music_corpus_reference_is_allowed_when_corpus_root_absent(self):
        with tempfile.TemporaryDirectory() as d:
            write_task(d, related_files=["local/music-source-candidates/pack/song.uge"])
            _, issues = validate(d, Path(d))
            self.assertFalse([item for item in issues if item[0] == "error"])

    def test_missing_local_music_corpus_reference_is_error_when_corpus_root_exists(self):
        with tempfile.TemporaryDirectory() as d:
            write_task(d, related_files=["local/music-source-candidates/pack/song.uge"])
            Path(d, "local/music-source-candidates/other-pack").mkdir(parents=True)
            _, issues = validate(d, Path(d))
            self.assertTrue(any(x[0] == "error" and "pack/song.uge" in x[3] for x in issues))

            Path(d, "local/music-source-candidates/pack").mkdir(parents=True)
            Path(d, "local/music-source-candidates/pack/song.uge").write_bytes(b"UGE")
            _, issues = validate(d, Path(d))
            self.assertFalse([item for item in issues if item[0] == "error"])
    def test_same_parent_warning_and_different_parent_allowed(self):
        with tempfile.TemporaryDirectory() as d:
            write_task(d); write_task(d, ident="WBS-001-01001"); _, issues=validate(d, Path(d)); self.assertTrue(any("同一親配下" in x[3] for x in issues))
        with tempfile.TemporaryDirectory() as d:
            write_task(d, ident="WBS-001-01000", title="親A"); write_task(d, ident="WBS-001-01001", title="親B"); write_task(d, ident="WBS-001-01002", title="同名", parent="WBS-001-01000"); write_task(d, ident="WBS-001-01003", title="同名", parent="WBS-001-01001"); _, issues=validate(d, Path(d)); self.assertFalse(any(x[0] == "error" for x in issues))
    def test_complete_group_with_incomplete_descendant_is_error(self):
        with tempfile.TemporaryDirectory() as d:
            write_task(d, ident="WBS-001-01000", type="group", actor="none", status="complete"); write_task(d, ident="WBS-001-01001", parent="WBS-001-01000"); _, issues=validate(d, Path(d)); self.assertTrue(any(x[0] == "error" for x in issues))

    def test_incomplete_group_with_all_complete_descendants_is_error(self):
        with tempfile.TemporaryDirectory() as d:
            write_task(d, ident="WBS-001-01000", type="group", actor="none", status="incomplete")
            write_task(d, ident="WBS-001-01001", parent="WBS-001-01000", status="complete")
            _, issues = validate(d, Path(d))
            self.assertTrue(any(x[0] == "error" and "全子孫がcomplete" in x[3] for x in issues))

    def test_nested_group_status_is_aggregated(self):
        with tempfile.TemporaryDirectory() as d:
            write_group(d, ident="WBS-001-01000", status="complete")
            write_group(d, ident="WBS-001-01001", status="complete", parent="WBS-001-01000")
            write_task(d, ident="WBS-001-01002", parent="WBS-001-01001", status="complete")
            _, issues = validate(d, Path(d))
            self.assertFalse(any(x[0] == "error" for x in issues))

if __name__ == "__main__": unittest.main()
