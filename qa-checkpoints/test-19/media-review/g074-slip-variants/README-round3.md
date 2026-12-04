# Round 3 (Claude, 2026-12-04 19:12 JST)

dot's round-2 comparison (3d849337): the en-US Aria control was recognized as slip/slip by both models, so the miss comes from the en-SG Luna rendering, not recognizer bias. v4 was closest (Small slip/slip, Base slip/sleep); the second "slip" ("The slip also lists") still reads as "sleep", which points at a lengthened vowel. Both new candidates keep v4's phoneme and are en-SG-LunaNeural, text unchanged:

- v5: `<prosody rate="+20%">` around the phoneme (shorter vowel), then the 120 ms break.
- v6: v4 with the break after each "slip" lengthened to 200 ms.

Azure F0, first attempt each (receipt-round3.jsonl, SSML in plan-variants3.json); libopus 56k review copies only.
