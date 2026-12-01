# 第 11／12 回：Speech Studio 匯出稿的歷史版本對照（2026-12-01）

**補充來源證據；仍未鎖定，不重建原題，不可錄音、抽題或發布。** 對照 [95 份原始匯出](speech-studio-export-2026-12-01/test11-test12-ssml.json) 與 [覆蓋／缺件表](speech-studio-coverage-2026-12-01.md)。原始匯出固定於 `c6864c1a878ad29b2e3309ceff074485ee3fe60a`，SHA-256 `c3c9ee072103b7c8661b13aeef046d8606e4d845547e671a8b7bbc41d6c0dc4b`，原檔不改。

95/95 原始 SSML 重新計算 UTF-8 SHA-256 均符合匯出索引。有 **12 份**對上當年的 SSML 雜湊：僅移除未使用的 `xmlns:mstts`、`xmlns:emo` 宣告、去掉整份開頭結尾空白；其中第 11 回 Part 1 另將自閉合標籤的 ` />` 正規化為 `/>`。沒有改發話、講者、停頓或順序；這是對照方法，不取代原檔雜湊。命中證明這份稿能追到特定歷史版本，不代表是最後通過的整組，更不等於找回原題。

| 匯出檔名 | 命中的歷史 SHA-256 | 範圍／使用限制 |
| --- | --- | --- |
| `shift-test11-p1-q001-q006-exact-options` | `af8d0b3c649276c555951745793b034c257eea53f98daca6a76d2270dea2c496` | 6 題 A–D 的基礎念法；檔名範圍不等於原圖或解答。 |
| `shift-test11-p2-q025-optionc-number-clarity` | `50f80edd8e267d0be2e305577d42b4a3eb8845c7c6c7d181789dec97b0c30355` | Q025 選項 C 的局部澄清，不是整題。 |
| `shift-test11-p2-q027-029-explicit-labels` | `5f17f47abf597f4e48eb5b85837fda3f1ad083bb5a77935b3928232863b95e13` | Q027–029 的歷史基礎稿；Q029 的 A／C 另有局部替換稿，不能只取整批舊稿。 |
| `shift-test11-p2-q030-031-explicit-labels` | `3886e5f5dfb9ea8e79f4e2f3ce1dc3e5f29e2287d704003ac941e3946eb7e77a` | Q030–031 的基礎口述稿。 |
| `shift-test11-p3-g032-g035-shared-stems` | `162d59041d4f273c5eb734c40416b96673f8b0382a28092009dc638c969cbe8f` | G032／G035 的共同基礎稿與念題。 |
| `shift-test12-p1-q006-option-c-r2` | `1da7037e3e1096ca31e9444097ea361a634637e25b24f3c00dc33773b483bb13` | Q006 的 C 選項局部修訂。 |
| `shift-test12-p2-q027-029-shared-r2` | `dcf6f49b9583926d1cfcd97af8c7a4b31f5a3ad9abed00fc96fd9844992d44d1` | Q027–029 的基礎稿；匯出另有三份各題修訂。 |
| `shift-test12-p3-g062-repair-elimu-l5-chart-r1` | `fb3a0489e552a6ee3e0b4439782ab917a2d572a3254bc19bb3bb76d86fc08189` | G062 舊 chart 用語，僅比對，不是當年通過的片段。 |
| `shift-test12-p3-g062-repair-elimu-l5-graph-r2` | `ab26d60afd9f487b1de0c3d4f7587b7cbaf44c224f73c5f8fb3fd1f0736ad5de` | G062 graph 用語；當年此局部 R2 通過語音與實際播放器驗收。 |
| `shift-test12-p3-t12-g032-q034-formal-repair-r4` | `ad72aebee766806fdf94c267c844a967e3d9640c522a055ef88773d30b74ea37` | 只修正式模式 Q034 口述題幹。 |
| `shift-test12-p3-t12-g059-l3-l4-spelled-r4` | `3e5f542288a518cc8a2b2e9d2d7c806d0f624cf1a94afd69422924392fb199f5` | G059 的 L3／L4 局部修訂，不是整組稿。 |
| `shift-test12-p4-t12-g092-q093-missing-symbols-r3` | `f58c7fd46f3fe3b3d41052f2be879de6db0f0f3f7130117d98ef75132035ba0f` | 只修正式模式 Q093 題幹；當年局部 R3 通過，練習稿不因此變更。 |

另有三處可從當年紀錄對到名稱、台詞與改動範圍，但**不是**以上 12 份雜湊命中：第 11 回 G098 取當年通過的「cracked top cover」R3 作比對，當年的 R2 已排除；第 12 回 G086 是局部 R4「every item」通過當年驗收，R3 未通過；第 11 回 G059 的 R2 只能對照含名字與「awards」的兩句修補，不是整組稿。這些紀錄不證明相應音檔目前存在或可用，也不核准獨立新版。原正解、閱讀、圖片與題解的缺件狀態不變。

第 13 回附帶查重：以固定稿源 `73682124e2d31eb6a414662b59f57254bafa250f` 的 54 組分角色共用台詞對 95 份匯出，移除 XML 標籤與非台詞角色名，做大小寫／撇號正規化，比對字詞序列。5,130 組配對中沒有連續五詞相同；15 組配對有四詞片段（13 個不同片段，含常見語句或跨台詞邊界）。這只是本批可取回台詞的初篩，不代表語意查重、題型查重或全庫驗收。
