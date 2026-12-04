# Test 19 · Private browser acceptance

> **Current G074 retake (ed34632b):** follow [the updated pinned build and scoped retest](README-retake-ed34632b.md). Keep existing b22d67dd evidence attributed to its original build. The full checklist below documents that earlier run.

Original build against published main `43c5576acf0f0faa01a4e88e5f59bf307421d4ef` and exact owner media `b22d67dd1abdcbdf1000a9b5a1e2d7c28fad0da5` for question-lock `t19-q-lock-v1` at `1101348235484dc29a131d1dc626dcc546bad4bb`. This is a private test candidate, not an exam lock or publication. Fetch both pinned versions in your own checkout before building. Use Python 3.12+, Git and ffprobe.

```sh
python qa-checkpoints/test-19/browser-regression/build.py --repo . --out ./test-19-private
python qa-checkpoints/test-19/browser-regression/serve.py --site ./test-19-private --port 8819
```

Compare `_qa/build-evidence.json` and `_qa/last-group-build-evidence.json` against the two expected hash files. The only production app delta is the audited 840 px chart allowlist for Q065, Q068 and Q095. A separate QA-only last-group fixture starts at G098; the recording, visibility handling and Reading timer are not patched. Use separate localhost ports and fresh isolated browser profiles, without sign-in.

1. **G001 playing and paused:** on visibility-qa.html use a genuine browser-level activate/return while playing, then while manually paused. Record trusted hidden and visible events, countdown freezes to display resolution, playing audio cursor advanced, and paused audio has no automatic play/seek. In a separate run refresh around 55 seconds; resume in place, then let G001 naturally end and G002 start at 0. Confirm no speed control or replay.
2. **G098 finishes hidden:** prepare via last-listening-qa.html. Let the original audio finish while hidden, then return: no advance/notice while hidden, at least 5,000 ms shown in foreground, then Q101 at 75:00. Repeat with a second hide during the notice (for example at 1.5 s), verifying hidden time does not accumulate.
3. **Reading expires on Practice Home:** choose Q101 A (correct) and Q102 B (wrong; key A), go to Practice Home and wait the real 75-minute deadline. Observe the prompt in Home, refresh during that prompt with the recorder installed before document scripts, verify the full post-refresh ≥5,000 ms prompt, unchanged deadline/answers and exactly one 1/200 result. Refresh after score and confirm no duplicate. Retain both pre- and post-refresh evidence.
4. **Charts at 320 px:** Section Practice → Listening, scroll Q065/Q068/Q095 charts horizontally, select/change an answer while open and verify non-zero scroll offsets persist. Confirm chart state does not leak to a different group. Check ordinary UI without extra hooks.

Use the approved non-headless Chrome with real Opus at 1× for tab cases; no attachment to the hidden exam tab, injected visibility events, synthetic audio "ended," clock changes or deadline overrides. Capture the original JSON, Chrome version, hashes, viewport/launch details and timings, identifying whether performed by Claude in the approved local browser or by Dot in its VM. Not evidence for physical iPhone, tab-strip mouse clicks, duplicated tabs or network interruptions.
