# Test 20 G065 "pads" re-render candidates (Claude, 2026-12-04 20:20 JST)

dot's hold (98f23985): in "The cleaning team will wash the pads after each group." (en-NG-AbeoNeural, formal about 36.15–36.35 s), the recognizers hear part(s)/pot/pat. "pads" is the direct cue for Q065, so Claude ruled: re-render only G065's shared speech, locked text unchanged, markup only. Learning from Test 19 G074, this round includes all candidates and a control at once. All are full G065 shared-speech renders, identical to the 2c754fa2 SSML except as noted:

- v1: `<phoneme alphabet="ipa" ph="pædz">pads</phoneme>`
- v2: v1 plus `<break time="120ms"/>` after "pads"
- v3: `<prosody rate="-15%">` around the v1 phoneme (longer vowel and voiced ending)
- dguy (control only, never deliverable; Part 3 needs en-NG here): both Abeo turns in en-US-GuyNeural, to tell the voice's "pads" from recognizer bias.

Azure F0, riff-48khz-16bit-mono-pcm, first attempt each (receipt.jsonl, SSML in plan-variants.json); libopus 56k review copies only. Original 82.65 s; v1 82.67, v2 82.96, v3 82.72, dguy 82.97 s.
