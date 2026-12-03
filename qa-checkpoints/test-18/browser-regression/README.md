# Test 18 · Private browser acceptance

Baseline main: `692d2f1d4c44d165d6e4044a82c9bdef539e4460` (Test 17 published). Authoring: `t18-q-lock-v2` at `faab19a9544d25fa84f33a67d00b1d72a6941cbe`. Media: `be5caa0544ce2c9f2e173c70ab33a1dd5d82338a` (recording v1, v2 corrected only Traditional Chinese display text). This does not publish, operate on a live account, or change locked content. Fetch the pinned Git objects in your own checkout before building. Use Python 3.12+, Git and ffprobe.

```sh
python qa-checkpoints/test-18/browser-regression/build.py --repo . --out ./test-18-private
python qa-checkpoints/test-18/browser-regression/serve.py --site ./test-18-private --port 8818
```

Before testing, compare `_qa/build-evidence.json` and `_qa/last-group-build-evidence.json` with `expected-core.json` / `expected-last-group.json`. The builder verifies the pack, exact question/graphic/receipt/media bindings and four baseline Git objects. Compatible chart-only overlay: Q065, Q095, Q098, all 840 px. The last-group page adds only a QA launch hook into the same application and does not skip/change the actual Reading timer. Use fresh isolated Chrome profiles and separate ports to avoid reusing test sessions.

## Native cases to close
1. **G001 visibility and reload:** trusted hide/return while playing, then again while manually paused. Background audio already playing may advance; the timer freezes, no seek/replay/auto-resume after a manual pause. In a separate attempt reload mid-play at about 55 seconds, see the same cursor paused, click Resume, then log native G001 ended and G002 beginning at 0.
2. **G098 natural end while hidden:** use `last-listening-qa.html`. Verify no notice until return, then at least 5,000 ms visible before the first Reading question shows 75:00. Repeat with a second hide before 5,000 ms to prove hidden time is excluded.
3. **Reading off the exam page:** after reaching Reading from real G098, select Q101 **C** (correct) and Q102 **A** (wrong; locked answer B). Go to Practice Home and wait the original 75-minute deadline without a virtual clock or changing storage. Reload during the warning with the observer installed at document start; verify its post-reload visible duration is at least 5,000 ms, deadline and choices unchanged, one result **1/200** with two answers and no duplicate warning/result after a final refresh.
4. **Ordinary charts at 320 px:** through Section Practice > Listening, expand Q095/Q098, pan, then change a selected answer; record chart left offset and root width before/after, and group-switch reset. Do not substitute the separate player diagnostic for ordinary practice.

Capture raw logs, Chrome version, viewport, method, real elapsed time, build hashes and saved-result rows. Use the already-authorized browser-level tab activation only; no synthetic visibility or media-ended events, no attachment to the hidden exam tab, no clock/deadline overrides. This is not manual owner input, physical iPhone/Safari, slow/failed network or duplicated-tab evidence. Use the private host, not production.
