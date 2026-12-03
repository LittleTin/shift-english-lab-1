# 第 16 回 c215e062：正式聽力重整後續播（Claude 本機自動化）

2026-12-03（UTC+09:00）由協調工作階段在業主電腦上執行，後由播放器工作階段整理上傳；方法與同層 README 相同：獨立暫存 Chrome 158、非無頭、螢幕外、靜音、真實音檔 1 倍速，真實時間；點擊與 `Page.reload` 經 CDP，未改時鐘、截止時間或音檔位置。不是手動測試，也不含實體 iPhone。

| | 讀數（見 runner.log） |
|---|---|
| 重整前 | G001 約 54.9 秒、播放中 |
| 重整後未操作 | 同一音檔、約 +0.02 秒、暫停；6 秒後位置不變 |
| 手動 Resume 後 | 約 57.9 秒、播放中 |
| 自然播完 | 接第 2 組，第一次讀到約 0.2 秒（從 0 起） |

原始見證紀錄由見證頁原樣 POST 存檔，未修改。`extra.cjs` 的 homeexpiry 模式不在這份紀錄內：第一次執行在答題前就停止，沒有結果，已另行修正重跑。

## SHA-256
- `extra.cjs` e761a08b046f7522e0c8cf159074e27edfdfa4d1a6c977981b0bfa6c93e21fe8
- `lib.cjs` faf90e9f9e48f5272b21e6355dae527d759f49d314836644ef13ae2c8df2624b
- `t16-reload-after.raw.json` 6adeb0d0d46d8558bd8268da81b52c58b5c09eb46363950a92e137ba70870235
- `t16-reload-before.raw.json` 44bc9e8a8bd94478a2598ed9290c635a59003cf08fa44899d4b2eed9da0e7636
- `t16-reload-browser.json` 040e40237d15ebf728f8ebb1d2d7d8ab246fb3be0f189927f896b7d3174b8b30
- `t16-reload-runner.log` 46a415d943a8a5c9060236ff02021710db075929c361b84537e899ec9d6b9c4f
