"""ko-content-lint — 한국어 유튜브·TTS 대본 검사 도구 모음 (표준 라이브러리만 사용)."""
import os as _os
import sys as _sys

# narration_structure_audit 가 같은 폴더의 narration_tone_audit 를 바로 불러 쓴다.
_here = _os.path.dirname(_os.path.abspath(__file__))
if _here not in _sys.path:
    _sys.path.insert(0, _here)

__version__ = "0.1.0"
