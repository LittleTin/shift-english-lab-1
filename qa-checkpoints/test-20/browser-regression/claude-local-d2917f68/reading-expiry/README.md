# 第 20 回候選站（main 53868705＋音檔 d2917f68）：正式閱讀到期、提示中重整（Claude 本機自動化，螢幕保持開啟重跑）

2026-12-04（UTC+09:00）21:31–22:50，在業主電腦上，用獨立暫存的 Chrome 158.0.8127.89，靜音、真實時間跑。沒有改時鐘、截止時間或儲存內容。

- 建站與 `../README.md` 相同：dot 工具 `c5bd5bc5`，埠 8910。
- 這是 Claude 的自動化測試，不是業主手動測試，也不含實體 iPhone。

流程與 `../../claude-local-2c754fa2/reading-expiry/README.md` 相同：

1. 從 last-listening-qa.html 開始，讓第 98 組在前景自然播完。
2. Q101 選 A（對），Q102 選 A（錯，正解 D）。
3. 按 Practice Home，等 75 分鐘自然到期。
4. 提示打開約 1.3 秒後重整；重整後的文件一開始就裝好觀察器。

這次與上一輪有兩點不同：

- 執行期間用 `SetThreadExecutionState(ES_DISPLAY_REQUIRED)` 讓螢幕保持開啟（21:30:52 起），沒有改電源設定。
- runner 多記兩次頁面的 `visibilityState`／`hasFocus()`：裝好觀察器時一次，截止當下一次。這是 `extra.cjs` 唯一的改動，第 38–39 行。

| 項目 | `headful-displayon/`（非無頭，螢幕外視窗，螢幕開著） |
|---|---|
| 第 98 組在前景自然播完 | 聽力提示 150677.3 → 155729.7，共 5,052.4 ms；`verify_foreground_witness.py` 判定前景一段、沒有再切走；關閉後 3.4 ms 進 Q101，計時 75:00 |
| 到期時的頁面狀態 | 在 Practice Home；裝好觀察器時與截止當下，`visibilityState` 都是 `visible`；`hasFocus()` 都是 false（視窗在螢幕外，沒有焦點） |
| 從截止到提示打開 | **516 ms**（截止 1796392143447，打開 1796392143963），標題為「Reading · Time is up」 |
| 重整後提示 | 1056.4 → 6116.3，共 **5,059.9 ms**，接著進入結果頁 |
| 截止時間與答案 | 不變（1796392143447；A、A） |
| 結果 | 只存 1 筆：1／200，作答 2 題，attempts 200 |
| 最後再重整，等約 15 秒 | 沒有再出現提示；active 為空，仍只有 1 筆 |

結論：第一輪 `headful-run1` 在截止後 20 秒內沒出提示，這次螢幕開著、頁面可見時，提示在 0.5 秒內打開。這符合上一輪的推測：Practice Home 的到期檢查是每秒一次的計時器，頁面被當成隱藏時，Chrome 會把它節流。所以那一輪的異常比較可能是測試環境造成，不是網站錯誤。這一份可以取代 `headful-run1`，作為「首頁到期時提示」的非無頭證據。

沒有測到：在其他頁面到期、儲存或題庫失敗、切走分頁時到期、慢載入、實體 iPhone。

## SHA-256
- `extra.cjs` ee6ec7174add54ad2cdabc3cc4e8114b8c0edae85e0a658f57cff50e6f02d462
- `headful-displayon/t20-homeexpiry-listening.raw.json` fbcb439a82bdd0bf7eb5845b357cdd5187f0d85c4280bd9c72416ac429d9fe09
- `headful-displayon/t20-homeexpiry-reload-browser.json` d9e86ba41b67370e19f015c501e28716fd6f1d81c0e02498c598bfcd6884ee1b
- `headful-displayon/t20-homeexpiry-reload.console.log` 07fdd0f777dac15cd48b8cf39e02e9bfc5bc838d63012a2da1cd43720cb4ebed
- `lib.cjs` eac35b9d1c18610a3401f65817e6175f7c2abd309133291c782a0efb14e28e04
