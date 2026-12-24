# Free skill changelog

## 1.2.0 — 2026-12-24

- Added a standalone read-only first check for an AI result on an explicitly supplied artifact or repository, even without a checkpoint.
- Report evidence per acceptance criterion: Verified / Not verified / Missing. Do not infer external results from file contents or screenshots.
- Added beginner copy-and-paste quick starts in both languages and an optional human-facing link to the full setup. Git recovery remains read-only and unchanged; no new permissions, scripts or dependencies.

## 1.1.1 — 2026-12-24

- Added a no-install synthetic portfolio checkpoint with a real evidence commit and SHA-256, plus a ready-to-copy read-only exercise for assistants with authorized GitHub access.
- Clarified the free skill's scope and the optional $10 whole-project setup toolkit. No paid component, automatic promotion, or account access is required for inspecting the free example.

## 1.1.0 — 2026-12-24

A read-only workflow improvement to the independently licensed **git-checkpoint-recovery** skill. The demo program itself is unchanged.

- Clear quick start from a fresh clone and an optional tamper-detection exercise.
- Check that the checkpoint comes from the pinned committed state and that local contents match.
- Detect conflicting task records and missing prerequisites before proposing a resume.
- Distinguish verified Git changes from missing external acceptance evidence; report PARTIAL instead of assuming success.
- Provide a decision table for STOP, BLOCKED, PARTIAL, NO-OP and READY. No automatic writes, network calls or purchases are introduced.

The free skill stays MIT-licensed. Update by obtaining the current SKILL.md from [GitHub](https://github.com/mirozdanie6v/viiversion-ai-coding-recovery-challenge/tree/main/skills/git-checkpoint-recovery) and following your assistant's normal skill installation or update instructions. Existing local installations do not update automatically.

For developers who want to configure the whole project workflow rather than only check an existing checkpoint, the separate [VIIVERSION Dot Development System v1.1.2](https://viiversion.com/en/dot-development-system/) commercial toolkit is available for $10 once. The free skill does not require it.
