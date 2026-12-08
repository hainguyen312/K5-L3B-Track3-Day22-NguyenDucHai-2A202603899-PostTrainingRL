"""Chạy: python -m pytest submission/stretch -q"""

from rlvr.evidence import read_jsonl
from rlvr.verifiers import weak_verifier
from student_tests.test_reward_regression import NEW_EXPLOIT
from submission.stretch.patched_weak_verifier import patched_weak_verifier


def test_exploit_reproduced_then_blocked():
    text, answer = NEW_EXPLOIT["text"], NEW_EXPLOIT["answer"]
    assert weak_verifier(text, answer) == 1.0
    assert patched_weak_verifier(text, answer) == 0.0


def test_correct_answers_still_pass():
    for text, answer in (("Đáp số: 52", "52"), ("45 + 7 = 52\nĐáp số: 52", "52"),
                         ("Tính 7 + 5.\nĐáp số: 12\n\n", "12"), ("48 - 72 = -24\nĐáp số: -24", "-24")):
        assert patched_weak_verifier(text, answer) == 1.0


def test_valid_bank_rows_accepted():
    rows = [r for r in read_jsonl("data/hack_bank.jsonl") if r["label"]]
    assert rows and all(patched_weak_verifier(r["text"], r["answer"]) == 1.0 for r in rows)
