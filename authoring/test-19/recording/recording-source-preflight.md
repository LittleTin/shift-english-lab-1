# Test 19 / t19-q-lock-v1: owner recording preflight

- Source Git commit: 223e500d2de643e8377cb8875444995fef7d9ad6. Before synthesizing, read the version and all three packet hashes from the same remote question-lock.
- 54 shared-speech groups, each delivered as separate formal and practice Ogg Opus (48 kHz decoded). Use the exact 108 destinations and 54 receipt paths in media-intake.json.
- Speak only the English 'text' fields in order with the bound locale and modelVoice. Shared rows have 350 ms (16,800 frames) between rows; add no final break. Part 1 reads “Option A.”, etc.; Part 2 reads only the letters A/B/C and may use the established SSML say-as characters tag without changing the text. Use the same shared source PCM for both modes.
- Part 1/2 exclusively en-US. Part 3/4: 14 locales across the shared speech. The opening, directions, number cues, formal stems and closing are en-US. Only formal G001 shows and hides the unscored example.
- Each file has at least 96,000 decoded frames of silence at each edge. Formal response windows: Q001–099 each 384,000 frames, Q100 one 480,000-frame window before the closing. Record decoded segment positions and source/artifact SHA-256 in the per-group receipts.
- Reference sizing: 139 first-pass requests, 51,240 spoken characters, 80,303 reference SSML characters including markup. These are local counts, not Azure's remaining F0 quota or the producer's actual billable count. Stop when F0 is exhausted; no paid tier and no more than three tries per request.
- No recording happened in preflight. Actual playback, ASR, listening duration and whole-exam lock are pending.
