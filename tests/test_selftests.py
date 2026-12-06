"""각 도구의 내장 자가검사를 그대로 돌린다: python -m pytest tests  (또는 python tests/test_selftests.py)"""
import os
import subprocess
import sys

PKG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ko_content_lint")
CASES = [
    ("cite_exact.py", "--자가검사"),
    ("narration_tone_audit.py", "--자가검사"),
    ("narration_structure_audit.py", "--자가검사"),
    ("pronounce_ko.py", "--self-test"),
    ("script_clean.py", "--self-test"),
]


def _run(script, flag):
    env = dict(os.environ, PYTHONIOENCODING="utf-8")
    p = subprocess.run([sys.executable, script, flag], cwd=PKG, env=env,
                       capture_output=True, text=True, encoding="utf-8")
    return p.returncode, p.stdout + p.stderr


def test_all():
    for script, flag in CASES:
        code, out = _run(script, flag)
        assert code == 0, f"{script} 실패\n{out[-2000:]}"


if __name__ == "__main__":
    bad = 0
    for script, flag in CASES:
        code, out = _run(script, flag)
        print(("통과 " if code == 0 else "실패 ") + script)
        bad += code != 0
    sys.exit(1 if bad else 0)
