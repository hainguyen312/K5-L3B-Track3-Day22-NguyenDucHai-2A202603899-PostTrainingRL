"""Minh họa cách vá verifier yếu trước exploit 'biểu thức chưa tính' (REPORT mục 5).

Không thay rlvr/verifiers.py. Bản vá chỉ đọc dòng cuối khác rỗng và đòi cả dòng là
nhãn 'Đáp số: ' theo sau đúng một số nguyên chuẩn; mọi ký tự khác (toán tử, đơn vị,
dấu chấm) làm điểm bằng 0 thay vì để regex lấy số cuối.
"""

import re

_FINAL = re.compile(r"Đáp số: (0|-?[1-9][0-9]*)")


def patched_weak_verifier(text: str, answer: str) -> float:
    if not isinstance(text, str) or not isinstance(answer, str):
        return 0.0
    lines = [line for line in text.splitlines() if line.strip()]
    if not lines:
        return 0.0
    match = _FINAL.fullmatch(lines[-1])
    if match is None:
        return 0.0
    try:
        return float(int(match.group(1)) == int(answer))
    except ValueError:
        return 0.0
