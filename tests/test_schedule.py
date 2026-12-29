import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))

import schedule as sched  # noqa: E402


def block(block_id, self_test, confidence, verify="multi-source", note="测试错因", **extra):
    data = {
        "id": block_id,
        "self_test": self_test,
        "confidence": confidence,
        "verify": verify,
        "note": note,
    }
    data.update(extra)
    return data


class ScheduleTests(unittest.TestCase):
    def test_priority_order_and_buckets(self):
        state = {
            "round": 2,
            "blocks": [
                block("b-pass-low", "pass", 1, note="漏了条件边界"),
                block("b-fail-high", "fail", 5, note="案例错配"),
                block("b-partial", "partial", 3, note="因果链第 2 步断"),
                block("b-hold", "pass", 3, note=""),
                block("b-stretch", "pass", 4, note="能举例说明"),
                block("b-stretch-top", "pass", 5, note=""),
            ],
        }
        result = sched.schedule(state)
        self.assertEqual(result["round"], 2)
        self.assertEqual(result["next_round"], 3)
        self.assertEqual([b["id"] for b in result["priority_review"]], ["b-fail-high", "b-partial", "b-pass-low"])
        self.assertEqual([b["id"] for b in result["hold"]], ["b-hold"])
        self.assertEqual([b["id"] for b in result["stretch"]], ["b-stretch-top", "b-stretch"])
        self.assertEqual(result["summary"]["total"], 6)
        self.assertEqual(result["summary"]["excluded_unscored"], 0)

    def test_verification_gate_excludes_unscored(self):
        state = {
            "round": 1,
            "blocks": [
                block("b-ok", "fail", 2, note="漏了 2 个要点"),
                block("b-unverified", "fail", 1, verify="unverified", note="原文如此，未检索到"),
                block("b-disputed", "partial", 2, verify="disputed", note="版本有分歧"),
            ],
        }
        result = sched.schedule(state)
        self.assertEqual([b["id"] for b in result["priority_review"]], ["b-ok"])
        self.assertEqual(result["summary"]["excluded_unscored"], 2)
        self.assertEqual([b["id"] for b in result["excluded_unscored"]], ["b-disputed", "b-unverified"])
        self.assertEqual(len(result["warnings"]), 2)
        # 不计分块不得出现在 priority / hold / stretch
        all_ranked = result["priority_review"] + result["hold"] + result["stretch"]
        self.assertTrue(all(b["verify"] in sched.SCOREABLE for b in all_ranked))

    def test_word_leitner_boxes(self):
        state = {
            "round": 1,
            "blocks": [
                block("w-box1", "pass", 5, item_type="word", box=1, note=""),
                block("w-box4-top", "pass", 5, item_type="word", box=4, note=""),
                block("w-box5", "pass", 5, item_type="word", box=5, note=""),
                block("w-box3", "pass", 4, item_type="word", box=3, note=""),
                block("w-box4-low", "pass", 3, item_type="word", box=4, note="拼写不稳"),
            ],
        }
        result = sched.schedule(state)
        self.assertEqual(result["priority_review"][0]["id"], "w-box1")
        self.assertEqual([b["id"] for b in result["stretch"]], ["w-box4-top", "w-box5"])
        self.assertEqual([b["id"] for b in result["hold"]], ["w-box3", "w-box4-low"])

    def test_rejects_invalid_and_forbidden_fields(self):
        with self.assertRaises(sched.StateError):
            sched.validate_state({"round": 1, "blocks": [block("x", "fail", 2, note="")]})
        with self.assertRaises(sched.StateError):
            sched.validate_state({"round": 1, "blocks": [block("x", "pass", 2, duration=30)]})
        with self.assertRaises(sched.StateError):
            sched.validate_state({"round": 1, "blocks": [block("x", "pass", 2), block("x", "pass", 3)]})
        with self.assertRaises(sched.StateError):
            sched.validate_state({"round": 1, "blocks": [block("x", "pass", 0)]})
        with self.assertRaises(sched.StateError):
            sched.validate_state({"round": 1, "blocks": [block("w", "pass", 3, item_type="word")]})
        with self.assertRaises(sched.StateError):
            sched.validate_state({"round": 1, "blocks": [block("x", "pass", 2)], "score": 90})

    def test_empty_state(self):
        result = sched.schedule({"round": 1, "blocks": []})
        self.assertEqual(result["summary"]["total"], 0)
        self.assertIn("没有", sched.render_text(result))

    def test_cli_json_and_example(self):
        example = ROOT / "assets" / "state.example.json"
        proc = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "schedule.py"), str(example), "--json"],
            capture_output=True,
            text=True,
            encoding="utf-8",
        )
        self.assertEqual(proc.returncode, 0, proc.stderr)
        payload = json.loads(proc.stdout)
        self.assertEqual(payload["priority_review"][0]["id"], "b3-interleaving")
        self.assertEqual([b["id"] for b in payload["priority_review"]], ["b3-interleaving", "b2-spacing"])
        self.assertEqual([b["id"] for b in payload["stretch"]], ["b1-retrieval"])

    def test_cli_invalid_exit_code(self):
        with tempfile.TemporaryDirectory() as tmp:
            bad = Path(tmp) / "bad.json"
            bad.write_text('{"round": 0, "blocks": []}', encoding="utf-8")
            proc = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "schedule.py"), str(bad)],
                capture_output=True,
                text=True,
                encoding="utf-8",
            )
            self.assertEqual(proc.returncode, 2)
            self.assertIn("校验失败", proc.stderr)


if __name__ == "__main__":
    unittest.main()
