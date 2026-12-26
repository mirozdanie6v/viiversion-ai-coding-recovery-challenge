# Free demo verification

The independent demo was run from disposable copies of the source with Git and Python 3. Four checks passed:

1. Resume without a checkpoint stops cleanly.
2. Start creates three real Git commits; separate resume and repeat invocations verify the marker once and preserve the exact HEAD.
3. Tampering with the verified project content is detected and prevents any replay.
4. Invalid machine status in the checkpoint is detected and prevents recovery.

A duplicate start also refuses to overwrite the workspace. These are tests of the free example, not the separate commercial product or any AI subscription.

The demo creates only a local disposable workspace. GitHub push and Dot connection are optional manual steps.

## Reproduce the automated acceptance suite

```sh
python -m unittest discover -s tests -v
python benchmark_recovery.py --trials 5
```

Both commands use temporary local Git repositories, not your existing project. Tests cover absent state, exact HEAD and bytes after resume/repeat, duplicate start, tampered data, invalid checkpoint contract, and unrelated uncommitted changes. The demo does not connect GitHub, run an AI model, or install the commercial toolkit.

### Observed local run, 26 Dec 2026 (UTC)

Python 3.12.16, Git 2.56.1: **6/6 tests passed in 2.823 seconds**. Five disposable trial medians with process overhead: start **474.305 ms**, resume **193.574 ms**, repeat **225.827 ms**. The benchmark prints every sample and the local runtime versions. Wall time varies by host and load; these numbers are not claims about AI output, commercial installation, or buyer productivity.
