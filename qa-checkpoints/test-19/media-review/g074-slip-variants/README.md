# Test 19 G074 "slip" re-render candidates (Claude, 2026-12-04)

dot's ASR heard both "slip" in G074 shared speech (formal ~72.8–73.2 s and ~75.9–76.4 s) as "sleeve"/"sleep". The sleeve/slip contrast is the clue for Q076, so Claude ruled: re-render only G074's shared speech, locked text unchanged, markup only. These are three full G074 shared-speech renders (en-SG-LunaNeural, same SSML as b22d67dd except the two "slip"):

- v1: `<phoneme alphabet="ipa" ph="slɪp">slip</phoneme>`
- v2: `<prosody rate="-20%">` around the v1 phoneme
- v3: `<prosody rate="-20%">slip</prosody>` (no phoneme)

Azure Speech F0, riff-48khz-16bit-mono-pcm, each first attempt (receipt.jsonl, SSML in plan-variants.json), then FFmpeg 7.1.1 libopus 56k mono 48 kHz for review only. These are not delivery files. Pick the variant your ASR hears as "slip" twice (and "sleeve" still as "sleeve"); Claude then composes G074 formal and practice from that exact render and delivers them as replacements.
