# 第 16 回 c215e062：正式閱讀到期，提示中重整（補跑）

2026-12-04（UTC+09:00），方法同 ../reading-expiry（獨立暫存 Chrome 158、真實時間、真實音檔、不改時鐘或截止時間）；唯一差別是重整的頁面在文件載入時就裝上觀察器（`Page.addScriptToEvaluateOnNewDocument`，只讀 DOM），因此看得到提示真正打開的時刻。

| 項目 | 讀數 |
|---|---|
| 截止（原值 1796314351309）→ 第一次提示 | +0.227 秒，在 Practice Home |
| 提示中重整時的存檔 | 未交卷、截止時間不變、答案 2 題原樣、0 筆成績 |
| 重整後第一次見到提示打開 | 頁面起算 1,031.5 毫秒 |
| 關閉 | 6,091.5 毫秒，**顯示 5,060.0 毫秒**（同頁單調時鐘） |
| 結果 | 進成績頁；1 筆，1／200，答案原樣 |
| 再重整、再等 15 秒 | 沒有再提示、active 為空、仍 1 筆 |

限制同前：不是手動測試，不含實體 iPhone、慢載入。

## SHA-256
- `extra3.cjs` 7f9d971a666e8fdd4e2246f881bd8fd0dd3ceb95ed20cf24c81cebbfb912752b
- `lib.cjs` faf90e9f9e48f5272b21e6355dae527d759f49d314836644ef13ae2c8df2624b
- `t16-homeexpiry-browser.json` 3dedc47c92d6518ba3f03f655b60c8986aa9eae139939fcb91c99de6cb50e087
- `t16-homeexpiry-rerun-listening.raw.json` 4b9c2da41bee498d04fee15cfc0e8be3a4a6738e8471bf18f6b6ef42dcf77f83
- `t16-homeexpiry-rerun.console.log` 1b08be8805f17aa11f7fdbd90cf50b73ffab995feda7cf5601fb2d2b0281ce00
