# Round 2 (Claude, 2026-12-04 18:55 JST)

dot's blind comparison (026855d9) found no v1-v3 candidate recognized as "slip". Round 2 separates "the voice's slip" from "the recognizer's bias after two earlier 'sleeve'":

- v4 (deliverable if it passes): en-SG-LunaNeural, `<phoneme ph="slɪp">slip</phoneme><break time="120ms"/>` at both "slip", so the final /p/ is released before the next word.
- dwayne (deliverable only with a recording-config bump): the original SSML with en-SG-WayneNeural instead of Luna; same locale, so the 14-locale Part 3/4 allocation is unchanged. Median F0 about 118 Hz (male) against Luna's about 182 Hz; same sample count as the original Luna render (the en-SG voices appear to share a duration model), different PCM.
- daria (control only, never deliverable; Part 4 needs en-SG here): the original SSML with en-US-AriaNeural. If Whisper still hears "sleeve" from Aria, the miss is the recognizer's context bias rather than the en-SG voice.

Azure F0, riff-48khz-16bit-mono-pcm, first attempt each (receipt-round2.jsonl, SSML in plan-variants2.json); libopus 56k review copies only.
