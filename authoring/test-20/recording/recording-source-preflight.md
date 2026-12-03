# Test 20 / t20-q-lock-v1: recording preflight

- Question sources: 4f09cc8cfb02471bceef6c97f7d07f9b694e6561. Verify the actual remote question-lock commit (different from the earlier source commit) and its three packet SHA-256 values before synthesis.
- 54 groups, one formal and one practice Ogg Opus per group, decoded at 48 kHz. Use the exact 108 audio paths and 54 receipt paths from media-intake.json. Both modes use the same shared speech source.
- Speak only the English text values. Do not speak speaker labels, translations or canonicalBareLabelText. Match the locale and modelVoice exactly. Shared rows have 16,800 frames (350 ms) between rows and no break after the final row. Part 1 reads “Option A.” and the like; Part 2 reads bare A/B/C (established say-as characters markers allowed without changing the text).
- Part 1/2 and formal directions/stems are en-US. Shared Part 3/4 speech covers 14 locales. Only formal G001 shows and hides the unscored example.
- Each file has at least 96,000 decoded silence frames at both edges. Formal Q001–099 each have 384,000 blank frames. Q100 has 480,000 blank frames before the closing. Include actual decoded boundaries and source and output SHA-256 hashes in the per-group receipts.
- 139 expected first-pass requests by the prior producer split convention, 55,542 spoken characters excluding markup/retries, estimated 76.08–98.72 minutes. These are local estimates only, not Azure billable units, measured minutes or remaining F0 quota. Wait for free F0 reset if insufficient; stop at exhaustion, no paid tier, at most three tries per request.
- No TTS was used here. Actual 45–100 minute acceptance, Opus decoding, alignment, ASR, browser and formal exam lock come after the matching media handoff.
