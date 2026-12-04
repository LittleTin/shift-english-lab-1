# Test 20 · Private browser test on the Test 19 release commit

> **Current G065 retake:** use [the updated pinned build and scoped retest](README-retake-d2917f68.md). Keep the original 2c754fa2 run under its original provenance.

Original build pin: main 538687059ffab8a3c6357a683730ef26cc83c441, original Test 20 media 2c754fa211605b0c2b8c58a39e3ad08fd73e3b9d, locked questions t20-q-lock-v2 at 4303eef6d637c22422eb4784cb52c55a6d71a174. The Test 20 build is provisional while G065/Q065 ("pads") awaits audio adjudication; no Exam Lock/Pages release. If a retake changes aggregate formal time, retain original build attribution and rerun affected checks on the replacement. Do not start a second 75-min test solely because an unrelated group changes; compare player, Reading questions/deadline, and final group before carrying results forward.

```sh
python qa-checkpoints/test-20/browser-regression/build.py --repo . --out ./test-20-private
python qa-checkpoints/test-20/browser-regression/serve.py --site ./test-20-private --port 8820
```

Check both build-evidence files against expected, in a new output folder and separate port. Python ≥3.12 and ffprobe. Chrome test profile is local, fresh, non-headless, without sign-in; guard this browser from session closure. Use real 1× Opus, no hidden-tab CDP attachment, synthetic visibility, altered deadlines, or fabricated scores.

1. G001 playing and paused: activate another browser tab and return; show trusted hidden/visible, countdown frozen, cursor advanced only during play, no resume/seek added to paused case. Refresh near 55 seconds, parked until manual resume; natural end advances to G002 at zero.
2. G098 backgrounds and returns: run unchanged QA fixture. End while hidden, return and record ≥5,000 ms foreground notice, then first Q101 at 75:00. Repeat with another hide while prompt has been shown ~1.5 seconds, counting only visible prompt time.
3. True-time 75-minute Reading at Practice Home: Q101 A (correct), Q102 A (wrong; key D). During the expiry notice reload with decision-free at-document-start observer. Check full ≥5,000 ms notice after reload, unchanged answer/deadline, only one saved 1/200, 2 answered, 200 attempts. Reopen, wait 15 seconds then verify no duplicate/notice. Save native non-headless browser metadata/logs plus raw last-group events, not merely an assertion.
4. 320 px: five chart questions Q041/Q065/Q083/Q089/Q098; expand and scroll, select/change answer and retain offsets; next group resets the scroll context.

Record real browser version, provenance (Claude approved local automation, not owner/manual or Dot VM), exact before/after hashes, known untested physical iPhone/native mouse/network/copy-tabs cases. Keep the source build pins in every raw log bundle.
