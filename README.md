# AI Coding Recovery Challenge

**Your AI session ends. Can your project pick up where it left off?**

**Before:** Your coding session stops. You have to explain the project again, work out which changes were finished, and hope you do not repeat a task.

**After:** Your completed work and next task are saved in Git. An authorized assistant can check that state and pick up from a verified checkpoint instead of starting over.

**Try it for free:** Run a small sample project, interrupt the session and see what happens when you resume. No AI subscription is required for the local demo. The free skill checks an existing checkpoint; it does not set up the full development workflow.

**Want that workflow for your real project?** The separate VIIVERSION Dot Development System toolkit includes the setup, project rules, task queue, saved state and verification tools. It costs **$10 once**, and works with your authorized Dot and GitHub access. AI usage limits still apply.

**[Try free — no installation](#try-without-installing)** · **[Get the full toolkit — $10](https://viiversion.com/en/dot-development-system/)** · [Инструкция на русском](README.ru.md) · [Русская страница продукта](https://viiversion.com/dot-development-system/)

> 🎁 **20 free developer licenses · new web installer.** [Open DDS and see live availability](https://dds.viiversion.com/). The v1.2 early-access wizard guides GitHub setup, isolated repository installation, verified Git commit and first Dot task. [Early-access details](https://github.com/mirozdanie6v/viiversion-ai-coding-recovery-challenge/issues/1). No payment or card required; the free MIT recovery skill remains separate and free for everyone.
> After DDS20 is allocated, the same installer provides a $10 NakoPay checkout with verified account-bound activation. [Public GitHub App](https://github.com/apps/viiversion-dds-installer) · [Product page](https://viiversion.com/en/dot-development-system/).

![15-second recovery demonstration](demo.gif)

The clip summarizes the separately verified commercial-kit acceptance run, while the independent free demo below reproduces the same basic recovery principle locally.

**Free skill update v1.2.0:** [What's new](CHANGELOG.md) · [Direct SKILL.md download](https://raw.githubusercontent.com/mirozdanie6v/viiversion-ai-coding-recovery-challenge/main/skills/git-checkpoint-recovery/SKILL.md)

## First check: Did the AI actually finish my task?

**Even if you have never set up a GitHub checkpoint**, upload the result your assistant produced (a file or screenshot), then ask:

> Check the output I attached against what I asked for. Tell me what you actually verified, what is missing, and what I should do next. Do not change anything or claim that external tests or a deployment passed without evidence.

The free skill can guide this read-only check of an actual artifact; the assistant must be able to read it. It cannot reconstruct an unavailable project or verify invisible actions. If you have GitHub access, the example below also lets you verify a real checkpoint and continue a project safely.

**[Try the full $10 toolkit](https://viiversion.com/en/dot-development-system/?utm_source=agent_skill&utm_medium=referral&utm_campaign=dds_free_recovery)**.

## Try without installing

Already using an assistant that can read public GitHub repositories? Copy this request into it:

> Use the public synthetic checkpoint at https://github.com/mirozdanie6v/viiversion-ai-coding-recovery-challenge/blob/main/examples/no-install/checkpoint.json. Resolve the repository's current main HEAD, verify that HOME-01's evidence commit is an ancestor, and compare the exact project file bytes at that commit and HEAD against the recorded SHA-256. Report the last verified task, the next pending task, and whether repeating HOME-01 would be a no-op. Read only, do not modify or execute anything. If authorized read access or a hash/ancestry check is unavailable, report the specific unverified check rather than guessing.

**What should you see?** If the checks succeed: HOME-01 (contact section) completed; HOME-02 (gallery) pending; request to redo HOME-01: NO-OP. The sample has a real Git evidence commit and recorded file hash, not a mock response. You can [inspect the checkpoint](examples/no-install/checkpoint.json) and [sample project](examples/no-install/project.txt) yourself. The assistant must have GitHub read access and the required read-only checks; no paid toolkit is required for this example.

**Want the same workflow for your own project?** The free skill checks existing checkpoints. The [full setup kit ($10)](https://viiversion.com/en/dot-development-system/) provides the files and instructions to set up project state, tasks and verification on your own authorized Dot and GitHub accounts.

## Try it in about a minute

Requirements: Git 2.28+ and Python 3.8+. Use a disposable folder.

```bash
git clone https://github.com/mirozdanie6v/viiversion-ai-coding-recovery-challenge.git
cd viiversion-ai-coding-recovery-challenge
python3 recovery.py start
python3 recovery.py resume
python3 recovery.py repeat
```

On Windows, use `py -3` instead of `python3` if needed.

1. **Start:** creates only the new `challenge-workspace/` directory beside the script. The demo commits a harmless sample change and records its exact commit and file hash.
2. **Resume:** close the terminal or open a fresh session, then run the command. It reads the actual checkpoint, checks the recorded Git object and current content, and tells you the next task.
3. **Repeat:** requests the completed task again. The demo detects the recorded completion, verifies it, and makes **no new commit**.

The expected outcome:

```text
Verified completed task: DEMO-01 | done
Next: DEMO-02 | pending
NO-OP: DEMO-01 was already verified. No new commit or duplicate change.
```

The actual SHA values differ in each run. If the sample has been altered, recovery stops safely rather than replaying a write.

## See a real recovery failure (optional)

Inside the disposable sample only, edit `challenge-workspace/project.txt` in a text editor: add a line and save. Run `python3 recovery.py resume` (Windows: `py -3 recovery.py resume`). The expected result is `STOP: Evidence does not match current content. Do not retry blindly.` The demo should not perform another commit or overwrite your edit. For another clean run, clone into a new disposable directory; do not reset a real project.

## Reproduce the verification

Run `python -m unittest discover -s tests -v` for the automated offline acceptance suite, or `python benchmark_recovery.py --trials 5` for a timed synthetic checkpoint run. [Test scope and measured local results](TESTING.md). No separate account or paid service is used.

## Try with your coding assistant

Open the generated workspace with an assistant that has access to your files and Git. In a new conversation copy this prompt:

> Read checkpoint.json and verify its evidence commit and current project.txt. Report what is already done and what comes next. Do not modify the project or repeat a completed task.

Optionally push only your disposable demo repository to your own private GitHub repository and repeat the read-only exercise with your authorized Dot/GitHub connection. The demonstration itself does not connect GitHub, change subscription limits, or guarantee tool access.

## Free read-only Agent Skill

[Git checkpoint recovery](skills/git-checkpoint-recovery/SKILL.md) is a standalone MIT-licensed skill for validating committed checkpoints and deciding what to resume after a session interruption. It does not write files, run the next task, perform purchases, or require a paid service.

Download the `SKILL.md` and place it in a directory named `git-checkpoint-recovery` under the skills location documented by your compatible assistant. Alternatively, open the file and give its contents to an assistant as instructions for a read-only recovery check. Ask: "Verify the current project's Git checkpoint and report the next task without making changes."

Browse the public skill in [Askill](https://askill.sh/skills/gh/mirozdanie6v/viiversion-ai-coding-recovery-challenge/@git-checkpoint-recovery), which indexes the same free MIT skill. You can inspect its source before installing; the canonical source is this GitHub repository.

## Tried the free recovery example?

[Share honest feedback (GitHub issue)](https://github.com/mirozdanie6v/viiversion-ai-coding-recovery-challenge/issues/new?template=feedback.md). Tell us what you tried, whether recovery worked, and what could be better. No purchase, star, or positive review is required. Please do not include credentials, private code or client data.

## Free skill or full toolkit?

| | Free MIT skill + example | Dot Development System v1.1.2 |
|---|---|---|
| Best for | Recovering and verifying an existing checkpoint | Setting up a structured AI development workflow for your own project |
| Included | Read-only recovery instructions and a reproducible local demo | Project rules, queue, state files, map, verification tools, tests and setup guide |
| Price | Free, MIT | $10 once, separate commercial license |

The free skill stays free. If it is enough for your workflow, keep using it. The commercial toolkit is optional.

## Want the prepared workflow for a real project?

**VIIVERSION Dot Development System v1.1.2 — $10 one time.**

The commercial self-install kit provides project rules, structured task state and queue, a project map, verification tools, tests and setup documentation to use with your own authorized Dot and GitHub accounts. The original commercial release was tested in an isolated repository with 14/14 offline regression checks passing. AI access and usage limits are separate.

**[Buy VIIVERSION Dot Development System — $10 one-time](https://nakopay.com/l/plink_p8xtib652l)**

English: https://viiversion.com/en/dot-development-system/

Русский: https://viiversion.com/dot-development-system/

This free demo is a separate original educational example, not the commercial source package. The free demo is MIT-licensed; the commercial kit is supplied under its separate non-exclusive commercial license. Machine-readable product information: [product.json](product.json).
