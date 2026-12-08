# 처음 기여하기 좋은 이슈 / Good first issues

아래는 게시 전 초안입니다. 각 항목은 독립된 작은 이슈로 옮길 수 있습니다.
These are draft issues that can be posted separately.

## 1. 불릿 기호 `•` 검출 / Detect the `•` bullet

**한국어 제목:** `script_clean`에서 `•` 불릿을 특수문자로 검출하기  
**English title:** Detect the `•` bullet in `script_clean`

**한국어 본문:** `ko_content_lint/script_clean.py`의 `_RE_MARK` 목록에는 `•`가 없고 `_is_emoji()`의 범위에도 들지 않아 `check("• 안내")`가 놓칩니다. `check()`가 이를 `특수문자`로 한 번만 보고하고 `clean()`이 지우도록 목록을 보완해 주세요. `_self_test()`에 무는 예 `• 안내`와 안 무는 예 `안내 · 설명`(의미 있는 가운뎃점 보존)을 넣어 주세요.

**English body:** In `ko_content_lint/script_clean.py`, `_RE_MARK` omits `•`, and `_is_emoji()` does not cover it, so `check("• 안내")` misses it. Update the pattern used by `check()` so it reports one `특수문자` hit and `clean()` removes the bullet. Add a bites case for `• 안내` and a does not bite case for `안내 · 설명` to `_self_test()`.

## 2. 밀리암페어 기호 읽기 / Read the milliampere symbol

**한국어 제목:** `pronounce_ko`에서 `㎃` 읽기 지원  
**English title:** Add a reading for `㎃` in `pronounce_ko`

**한국어 본문:** `ko_content_lint/pronounce_ko.py`의 `SYMBOL`과 숫자 뒤 기호를 찾는 `_PAT_SYM`에 `㎃`가 없습니다. 두 곳을 보완해 `_spans_for()`가 `5㎃`를 한 덩어리로 제안하게 해 주세요. `_self_test()`에 이를 무는 예로, 일반 글자 `5mA`를 안 무는 예로 넣어 주세요. `5mA`는 다른 갈래로 검출될 수 있으므로 `㎃` 기호 검출만 제외되는지 확인해 주세요.

**English body:** `SYMBOL` and the numeric-symbol pattern `_PAT_SYM` in `ko_content_lint/pronounce_ko.py` omit `㎃`. Update both so `_spans_for()` proposes one reading for `5㎃`, and add this bites case to `_self_test()`. Use `5mA` as a does not bite case specifically for the `㎃` symbol rule; other detections may still apply.

## 3. 짧은 인용문 추출 / Extract short quotations

**한국어 제목:** 짧은 따옴표 인용을 `판정불가`로 전달하기  
**English title:** Pass short quoted text through to the inconclusive result

**한국어 본문:** `ko_content_lint/cite_exact.py`의 `_QUOTES`는 따옴표 안이 4자 이상일 때만 잡습니다. 그래서 `인용추출('그는 “네”라고 했다')`는 문장 전체를 반환하고, `판정()`의 짧은 인용용 `판정불가` 경로가 작동하지 않습니다. `인용추출()`이 짧은 따옴표도 추출하도록 고치고 `_self_test()`에 무는 예 `“네”`, 안 무는 예 `따옴표 없는 문장`을 추가해 주세요. 기존 4자 이상 인용도 유지해 주세요.

**English body:** `_QUOTES` in `ko_content_lint/cite_exact.py` only extracts quotes of at least four characters. As a result, `인용추출('그는 “네”라고 했다')` returns the whole line instead of letting `판정()` classify the short quote as `판정불가`. Extend `인용추출()` and `_self_test()` with a short quoted case and an unquoted line case, while keeping existing long quote behavior.

## 4. 도움말에 규칙 수 표시 / Show the rule count in help

**한국어 제목:** `narration_tone_audit --help`에 현재 규칙 수 안내하기  
**English title:** Show the current rule count in `narration_tone_audit --help`

**한국어 본문:** `ko_content_lint/narration_tone_audit.py`의 `main()`은 `argparse` 도움말을 만들지만 실제 규칙 수는 설명하지 않습니다. `RULES`에서 수를 계산해 도움말에 넣고 `_self_test()`에서 출력이 실제 수와 일치하는지 확인해 주세요. 고정 숫자를 다시 적지 말아 주세요.

**English body:** `main()` in `ko_content_lint/narration_tone_audit.py` builds the CLI help without saying how many rules are active. Derive the count from `RULES`, include it in the help text, and verify in `_self_test()` that the displayed count matches the registry. Avoid a second hard-coded count.

## 5. 번호 목록을 구조 측정에서 제외 / Exclude numbered lists from structure measurement

**한국어 제목:** 제목 없는 대본의 번호 목록을 구조 검사에서 제외하기  
**English title:** Ignore numbered list lines in headerless structure audits

**한국어 본문:** `ko_content_lint/narration_structure_audit.py`의 `prepare()`는 `[멘트]` 헤더가 없는 글에서 `#`, `|`, `>`, `[`로 시작하는 줄만 걸러냅니다. `1. 준비물` 같은 번호 목록은 대본 문장처럼 셀 수 있습니다. `prepare()`에서 이런 메모 목록을 제외하되 실제 내레이션인 `1.5% 올랐어요.`는 보존해 주세요. `selftest()`에 두 사례를 넣어 문장 수와 결과를 확인해 주세요.

**English body:** In `ko_content_lint/narration_structure_audit.py`, `prepare()` filters some non-script lines in headerless input, but a note such as `1. 준비물` can still enter sentence counts. Exclude numbered list notes while preserving narration such as `1.5% 올랐어요.` Add both cases to `selftest()` and check the resulting sentence count.
