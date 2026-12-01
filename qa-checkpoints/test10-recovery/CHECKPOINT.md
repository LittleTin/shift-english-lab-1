# Test 10 editorial recovery checkpoint

Development source only, not a release or lock. Of the 200 questions, the previous 159 original question files are unchanged. This checkpoint adds the independently reviewed 41 missing listening questions in their original numbered folders and the two accepted Part 1 image assets. The question identity is based on the recovered authoring IDs. No runtime pack, catalog entry, validation receipt for missing audio, or release lock is included.

Verified additions: Q005–006, Q050–070 and Q083–100. Listening and reading each have 40 advanced, 50 intermediate and 10 easy items individually. The 15 replaced listening groups still require their independent practice/formal Opus media and final audio/group manifests. The group plan is preparation, not a release manifest. Keep the approved scope and do not modify the preserved original questions.

See `manifest.json` for the exact file hashes to continue from this branch.

## 2026-12-01 audio for the ten missing listening groups

Practice and formal Opus are now staged at the intended authoring paths for t10-g053, g062, g065, g068, g083, g086, g089, g092, g095 and g098 (Q053–055, Q062–070, Q083–100). The owner directed this commit before independent audio review so that dot can review it; the audio is **not yet accepted, not locked and not releasable**. The exact SSML, render hashes, cut points, formal phases and decoded checks are in `audio-render-2026-12-01.json`. Pending: blind ASR against the approved script and stems, speaker/accent and answer-bearing details, native playback, and the whole-round timeline, lock and release gates.

## 2026-12-01 formal audio re-composed to the t10-q-lock-v1 manuscripts

After the question lock (`64bc5442`), the owner asked whether the ten groups above need new audio. The speech rows and stem lines of all ten groups equal the locked manuscripts, so the practice files are unchanged. The formal files did not follow the locked order: they had no group-range line, an extra 1 s gap after the shared speech, and t10-g098 had an 8 s Q100 window and no closing. They were re-composed from the same shared render as practice: group-range line, 350 ms, shared speech, each stem with its 8 s window (Q100 10 s), the closing after Q100, and 2 s edges. Only the 11 new Aria lines were synthesized. Cut points in 48 kHz frames, sources and hashes are in `audio-t10-q-lock-v1-2026-12-01.json`. Still pending media acceptance (blind ASR, native playback and the whole-round timeline); not exam-locked and not releasable.

## 2026-12-01 eleven more groups rebuilt to the t10-q-lock-v1 manuscripts

The owner asked to check the other 44 groups against the question lock and rebuild the ones that differ. 33 pairs match. These 11 were rebuilt, practice and formal, from fresh renders of the locked text: t10-g001 (new opening, Part 1 direction and unscored example), g005 and g006 (old recordings read "Option A" to "Option D"), g007, g032 and g071 (new part directions), g035 and g041 (range line "conversation and graphic"), and g050, g056 and g059 (recovery recipe without the range line). Shared speech follows dot's Speech Studio conventions, reproduced from the lock text and checked against the documents by SHA-256; g050 keeps the reviewed IPA for "hall". Phases, cut points in 48 kHz frames, sources and the replaced file hashes are in `audio-t10-q-lock-v1-rebuild-2026-12-01.json`. Still pending media acceptance (blind ASR, native playback including the g001 example image, and the whole-round timeline); not exam-locked and not releasable.

## 2026-12-01 comparison of the other 44 groups with the question lock

Evidence that the 33 reused audio pairs match t10-q-lock-v1 and why the other 11 were rebuilt in `d93b2b6f` is in `audio-lock-check-44-2026-12-01.json`: exact receipt per file, phase order and lengths, source files unchanged since the audio commit, range-cue wording by envelope match, and spoken option labels ("A.", not "Option A."). Spoken numbers were not recognized word by word; blind ASR and native playback are still required for media acceptance.
