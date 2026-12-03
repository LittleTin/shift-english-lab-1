# 第 18 回 692d2f1d：正式閱讀到期、提示中重整（Claude 本機自動化）

2026-12-04（UTC+09:00）03:13–04:32，在業主電腦上、獨立暫存 Chrome 158.0.8127.89，靜音，真實時間，沒有改時鐘、截止時間或儲存內容。從第 98 組聽力自然播完開始，Q101 選 C（對）、Q102 選 A（錯），按 Practice Home，等 75 分鐘自然到期；提示打開約 1.3 秒後重整，觀察器在重整後的文件一開始就裝好。點擊與讀取經 CDP。不是業主手動測試，也不含實體 iPhone。

| 項目 | `headful/`（非無頭、螢幕外） | `headless-backup/`（無視窗備援） |
|---|---|---|
| 第 98 組在前景自然播完，聽力提示 | 143912.8 → 148966.0，5,053.2 ms，進 Q101 75:00 | 143992.1 → 149044.2，5,052.1 ms，進 Q101 75:00 |
| 到期時所在頁 | Practice Home | Practice Home |
| 截止到提示打開 | 287 ms | 228 ms |
| 重整後提示 | 1053.7 → 6112.8，**5,059.1 ms**（同頁單調時鐘） | 1053.3 → 6113.7，**5,060.4 ms** |
| 重整前後截止時間與答案 | 不變（1796326268178；C、A） | 不變（1796326270498；C、A） |
| 結果 | 只存 1 筆，1／200，作答 2 題 | 同左 |
| 最後再重整，再等約 15 秒 | 沒有再提示、active 為空、仍只有 1 筆 | 同左 |

- 兩份同時執行，彼此用不同埠和設定檔。`headless-backup` 的 `-browser.json` 的 `args` 含 `--headless=new`，其中 `method` 沿用同一段文字寫 headful，以 `args` 為準。
- 第一次執行（`aborted/`）沒有結果：測試用的 Chrome 在 03:00:42 被正常關閉（設定檔 `exit_type` 為 Normal、沒有當機紀錄），離到期還有約 12 分鐘，原因不明，不計入證據。重跑版的腳本多了每 30 秒確認瀏覽器還在。
- 未涵蓋：其他頁面到期、儲存或題庫失敗、切走分頁中的到期、慢載入、實體 iPhone（前面幾項另有 Claude 的模擬測試）。

## 更正（`../README.md`，02351fe0）
`../README.md` 的「畫面倒數最多慢約 2 秒」是手算錯誤。用同一份原始紀錄照程式的整秒取整方式重算，畫面與預期最多差 1 秒，和 bd170590 的複核一致。該檔不改，以本段為準。

## SHA-256
- `aborted/homeexpiry-window-closed-0300.console.log` 4d2372ff784d931c1e0e2e0678d8e3d920e38f921ed8df1a8a7afb76099163b6
- `extra.cjs` 61459d17bfd3655f785be3c59a4af5d89e9d421a3766dc1d769cba849e1e4d3e
- `headful/t18-homeexpiry-listening.raw.json` 14e3dbc7e575968925ef36d7cefa2c740c2c20700cf286f62e7dfd0f9de8f367
- `headful/t18-homeexpiry-reload-browser.json` be43bd26917e999db3387d476f2ca010baab57b53bd1daf685bd8c0142db582b
- `headful/t18-homeexpiry-reload.console.log` 57f4f967a0a3d7b7fb0202e4d51409c0910ce6dfda2a2b6b6a86674f8cdbda8b
- `headless-backup/t18-homeexpiry-listening.raw.json` 8f46433bd9651e9ebb94f47849629bb80349888e710c05fd459fe9e8ba4ab0c5
- `headless-backup/t18-homeexpiry-reload-browser.json` 5b732cdf887aa20ec91dc87855730fbb84961d4efe5655d7c5d3342c4cde95cc
- `headless-backup/t18-homeexpiry-reload.console.log` 0f7bfc1c68889eb514ab267dea4dc8e354380dac81df68a94fd36c1a76de659b
- `lib.cjs` eac35b9d1c18610a3401f65817e6175f7c2abd309133291c782a0efb14e28e04
