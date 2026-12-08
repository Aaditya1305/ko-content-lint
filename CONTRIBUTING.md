# 기여 안내 / Contributing

## 한국어

처음 오신 분의 이슈와 PR도 환영합니다. `GOOD_FIRST_ISSUES.md`에서 작은 작업을 골라도 좋습니다.

저장소 루트에서 다음 명령으로 다섯 도구의 내장 자가검사를 실행하세요:

```bash
python tests/test_selftests.py
```

새 린트 규칙을 추가하거나 기존 규칙을 바꿀 때는 해당 도구의 자가검사에 **무는 예**(검출해야 하는 입력)와 **안 무는 예**(검출하면 안 되는 입력)를 각각 넣어 주세요. 가능하면 기대하는 출력이나 종료 코드까지 확인하세요. PR 하나에는 규칙 하나만 담아 검토하기 쉽게 해 주세요. 런타임 의존성은 Python 표준 라이브러리로 유지해 주세요.

PR 설명에는 바꾼 도구와 규칙, 두 예시, 시험 결과를 적어 주세요.

## English

Issues and pull requests from first-time contributors are welcome. `GOOD_FIRST_ISSUES.md` offers small starting points.

Run the five tools' built-in self-tests from the repository root:

```bash
python tests/test_selftests.py
```

For each new or changed lint rule, add a **bites** example (input the rule must flag) and a **does not bite** example (input it must leave alone) to that tool's self-test. Check the expected output or exit code where practical. Keep each PR to one rule so it is easy to review. Keep runtime dependencies within the Python standard library.

In your PR description, identify the tool and rule, show both examples, and include the test result.
