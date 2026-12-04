# 第 20 回 2c754fa2：正式閱讀到期、提示中重整（Claude 本機自動化，第一輪）

2026-12-04（UTC+09:00）20:09–21:29，在業主電腦上、獨立暫存 Chrome 158.0.8127.89，靜音，真實時間，沒有改時鐘、截止時間或儲存內容。建站同 `../README.md`（dot 工具 `d04a1db1`、main 53868705、音檔 2c754fa2）。從 last-listening-qa.html 讓第 98 組在前景自然播完，Q101 選 A（對）、Q102 選 A（錯，正解 D），按 Practice Home，等 75 分鐘自然到期；預定在提示打開約 1.3 秒後重整，觀察器在重整後的文件一開始就裝好。不是業主手動測試，也不含實體 iPhone。腳本與第 19 回相同（`extra.cjs`）。

| 項目 | `headful-run1/`（非無頭、螢幕外） | `headless-backup/`（無視窗備援） |
|---|---|---|
| 第 98 組在前景自然播完，聽力提示 | 150703.5 → 155756.5，5,053.0 ms，關閉後 4.5 ms 進 Q101 75:00 | 150640.6 → 155693.1，5,052.5 ms，關閉後 3.8 ms 進 Q101 75:00 |
| 到期時所在頁 | Practice Home | Practice Home |
| 截止到提示打開 | **截止後 20 秒內都沒有打開**（觀察器只有一筆、`modal` 未開；`modal-content` 裡是之前聽力提示留下的文字，對話框是關的） | 510 ms |
| 重整 | 未等到提示，runner 在截止後約 20 秒照流程重整 | 提示打開約 1.3 秒後重整 |
| 重整後提示 | 1937.3 → 7936.0，5,998.7 ms | 1054.1 → 6113.3，**5,059.2 ms** |
| 截止時間與答案 | 不變（1796387280964；A、A） | 不變（1796387313153；A、A） |
| 結果 | 只存 1 筆，1／200，作答 2 題，attempts 200 | 同左 |
| 最後再重整，再等約 15 秒 | 沒有再提示、active 為空、仍只有 1 筆 | 同左 |

**headful-run1 不能當作「首頁到期時提示」的證據。** 同一套流程在第 18、19 回的非無頭執行（螢幕有人使用時）都在 0.2–0.4 秒內出提示，這次的無頭備援也正常。差別最可能在環境：這段時間沒人操作電腦（Windows 螢幕逾時 15 分鐘，系統紀錄 20:55 有一次 SessionUnlock），螢幕外的非無頭視窗可能因螢幕關閉或鎖定而停止繪製或被節流。這只是推測，紀錄裡沒有可見狀態可以證實。因此 21:31 另用最終候選站（c5bd5bc5／d2917f68）重跑非無頭一份，執行期間以 `SetThreadExecutionState(ES_DISPLAY_REQUIRED)` 保持螢幕開啟（不改電源設定），runner 只多記截止當下的 `visibilityState`／`hasFocus()`，結果另推。

未涵蓋：其他頁面到期、儲存或題庫失敗、切走分頁中的到期、慢載入、實體 iPhone。

## SHA-256
- `extra.cjs` b52e00ba82b6450067b9b123f7a4023ab4f0bb287ae87c094c7cabe8201f154b
- `headful-run1/t20-homeexpiry-listening.raw.json` d3137f053fb5eca2df8de1cbebbf0e933455ee943b313fdfa153316a4c36ed96
- `headful-run1/t20-homeexpiry-reload-browser.json` 84ca3dee0b8c5b8edb39596ad920444bcad51fe664db896b09d760cb9862e4dc
- `headful-run1/t20-homeexpiry-reload.console.log` ba79fb2553cdf424fc7ee5683ce3dffde4da4feeb9efa711ae490bf4b1b9ba63
- `headless-backup/t20-homeexpiry-listening.raw.json` 354e1ef6e533f2dd1b875d0df564e83b75ea7f3da9048476211f9a6a684f59cc
- `headless-backup/t20-homeexpiry-reload-browser.json` c9e250cee3e0a076eb1bb2760b5d379d5025b8206bb0191f2a2e978d62f18ac3
- `headless-backup/t20-homeexpiry-reload.console.log` 8b645227dbc81b376de216e4e0445364e9304ced1c15ab22f18868e4d284effb
- `lib.cjs` eac35b9d1c18610a3401f65817e6175f7c2abd309133291c782a0efb14e28e04
