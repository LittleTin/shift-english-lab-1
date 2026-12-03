# 第 17 回 c215e062：正式閱讀到期（Claude 本機自動化）

2026-12-03（UTC+09:00）在業主電腦上，獨立暫存 Chrome 158、非無頭、螢幕外、靜音，真實時間，沒有改時鐘或截止時間；從第 98 組聽力自然播完開始，作答 101、102 題後按 Practice Home 等待 75 分鐘自然到期。點擊與讀取經 CDP。不是手動測試，也不含實體 iPhone。前一個工作階段第一次執行在答題前就停止、沒有結果，本份是重跑。

| 項目 | 讀數（runner 紀錄） |
|---|---|
| 到期時所在頁 | Practice Home（可見） |
| 提示出現 | 截止後 0.935 秒，標題「Reading · Time is up」，`closedby=none` |
| 提示顯示 | 單調時鐘 5,054.2 毫秒（4654305.6 → 4659359.8） |
| 結果 | 進成績頁；只存 1 筆，1／200，作答 2 題（101 對、102 錯），其餘空白，答案原樣 |
| 完成後重整、再等 15 秒 | 沒有再提示、active 為空、仍只有 1 筆 |

未涵蓋：其他頁面到期、儲存或題庫失敗、切走分頁中的到期、慢載入、實體 iPhone（這些另有 Claude 的模擬測試）。

## SHA-256
- `extra.cjs` e0964221d0b4375cd40413c64db79095efb6d58a0527c6134b3e1ef02e066927
- `lib.cjs` faf90e9f9e48f5272b21e6355dae527d759f49d314836644ef13ae2c8df2624b
- `t17-homeexpiry-browser.json` 4ce8b65f7d39bc64cd8d0367bedb8deb5c603bf4857124a20d618e120a8a2fbe
- `t17-homeexpiry-listening.raw.json` ae62831c746b99c4439843c77fabb26255abc48b407c6c34a151a4f97e2be6f7
- `t17-homeexpiry.console.log` 63502a45ed270f56cceb65e4743950b7f111abfdd98882d0dc0915ebbd8e4a1c
