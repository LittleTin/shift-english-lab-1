# Test 16 · Formal listening time forecast (before any recording)

As of authoring reference e3aa1f0, 34 listening groups and 70 scored items. No synthesis, no audio inspection, no estimated value in application runtime. Reference: main 5b6aa4a8, Test 15 playback plan duration 3983.562 s (66.39 min), decoded-Opus actual durations for that released round only. Count words from each authored English turn, splitting on whitespace, without cue labels, questions read separately, or common directions. Part 1 recorded in individual options is naturally paced differently from longer speech.

| Part | T15 words / actual passage-only speech s | T16 draft words / existing groups | Still missing groups |
| --- | ---: | ---: | ---: |
| 1 | 209 / 121.0625 | 446 / 6 | 0 |
| 2 | 1342 / 612.23094 | 557 / 10 | 15 |
| 3 | 2075 / 762.58969 | 2066 / 9 | 4 |
| 4 | 1569 / 563.90940 | 2262 / 9 | 1 |

Forecast formula: take the released T15 full duration and add, per Part, the word-count change times that Part's measured T15 passage seconds per word. This isolates passage length while provisionally holding cue, spoken question stem, standard gap, instructions, and answer blank time unchanged. Accent/voice, stress and numbers will vary, so this is not an actual or a guarantee.

- Extrapolating the current draft mean per group through the remaining five long and fifteen short groups gives **80.29 min**, before changes in spoken question stems/voice speed. This could cross the 80-minute review threshold.
- Writing the remaining 15 Part 2 groups at about 48 words each, the remaining 4 Part 3 groups at about 175 words each, and the last Part 4 group at about 190 words gives **77.71 min** under the same planning assumptions.
- Prefer concise, natural spoken wording; remove repetition and background that tests no relevant inference. These are planning averages, not per-item caps. Do not shorten required rest windows, change 1× speed, remove evidence, or use confusing phrasing. If a reviewed item needs shortening, reblind and revalidate bilingual material and ordering before question lock. Consider simplifying repeated Part 1 descriptions while preserving exactly the tested visual distinctions if needed.
- Before question lock, refresh estimates with all actual scripts and question prompts, including directions and the unscored example. During media acceptance use absolute 48 kHz decoded samples across all 54 formal groups, not this estimate. Do not publish over 80 minutes without owner decision under SHIFT-SPEC.
