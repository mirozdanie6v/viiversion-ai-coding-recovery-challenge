# Free demo verification

The independent demo was run from disposable copies of the source with Git and Python 3. Four checks passed:

1. Resume without a checkpoint stops cleanly.
2. Start creates three real Git commits; separate resume and repeat invocations verify the marker once and preserve the exact HEAD.
3. Tampering with the verified project content is detected and prevents any replay.
4. Invalid machine status in the checkpoint is detected and prevents recovery.

A duplicate start also refuses to overwrite the workspace. These are tests of the free example, not the separate commercial product or any AI subscription.

The demo creates only a local disposable workspace. GitHub push and Dot connection are optional manual steps.
