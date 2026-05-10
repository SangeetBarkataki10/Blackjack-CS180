# Agent Prompt Pack (Blackjack-CS180)

## Core Implementation Prompt
Use this after writing failing tests.

```text
I am implementing the Storage layer for Blackjack-CS180.
Context: Read FUNCTIONALITY.md, CONTRACT.md, and tests/storage/test_storage.py.
Goal: Implement src/storage/storage_handler.py.
Requirements:
1. Implement local storage logic consistent with CONTRACT.md storage responsibilities.
2. Provide a `save(path: str, data: dict) -> str` function matching tests/storage/test_storage.py.
3. Validate required input fields before saving; return "error" when fields are missing.
4. Detect duplicate paths before writing; return "exists" for repeated saves.
5. Return exactly one of: "success", "exists", or "error" for save().
6. Keep logic modular and easy to test with no external service dependencies.
```

## Guardrail Prompts
- Storage implementation issue:
  - `Use local Python storage logic; do not rely on Google Sheets or external APIs.`
- Missing duplicate check:
  - `Check for an existing file path first; do not rely on file write failure alone.`
- Wrong return contract:
  - `Only return one of: "success", "exists", or "error" for save().`

## Verification Prompt
```text
Now run tests and explain which test validates each required behavior:
- success path
- duplicate path
- missing-fields error path
If any test fails, update implementation only (do not weaken tests).
```
