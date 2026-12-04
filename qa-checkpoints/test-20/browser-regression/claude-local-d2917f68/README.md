# 第 20 回候選站（main 53868705＋音檔 d2917f68）：G098 背景播完重跑（Claude 本機自動化）

2026-12-04（UTC+09:00）20:29–20:32，在業主電腦上以自動化腳本跑，依 dot `README-retake-d2917f68.md`。不是業主手動測試，也不是 dot VM 的測試。

- 建站：dot 工具 `c5bd5bc5`（`core.autocrlf=false` 取出）以 `--repo` 建在新的空資料夾，新埠 8908，沒有沿用舊站。`build-evidence.json`、`last-group-build-evidence.json` 與 `expected-core.json`、`expected-last-group.json` 逐項相同；建站總長 5,003.815 秒。G065 正式／練習檔已換成新檔，G098 正式檔與舊站相同（`5d395892…`）。
- 瀏覽器與方法同 `../claude-local-2c754fa2/README.md`：Chrome 158.0.8127.89、獨立暫存設定檔、非無頭、螢幕外、靜音、原速真實解碼；DevTools `/json/activate` 切頁，隱藏期間沒有 CDP 連線；runner 相同。

| 案例 | 讀數 |
|---|---|
| G098 在背景自然播完 | 130.33 秒時切走；`pause`／`ended` 在 hidden（151.26 秒，音檔 142.437 秒）；返回（166.18 秒）81 ms 後才出現提示。`verify_foreground_witness.py`：前景 **5,052.1 ms**（一段，166,262.0 → 171,314.1），關閉後 5.1 ms 進 Q101，75:00，`droppedSamples` 0 |

G001 兩種切頁、提示中再切走、重整、五張圖 320 px 與 75 分鐘閱讀到期，維持原建站 `d04a1db1`／音檔 `2c754fa2` 的紀錄，不改標成這次建站的結果。

## SHA-256
- `build-evidence.json` 08b650867cd55d711aac7fed21934f0c57790c4e7dd3e0e7019447be1bc2cad8
- `last-group-build-evidence.json` 04cbe42cc221ec972146f0f9675d20fe50b996cf59432fde19d32ae420fbc7c7
- `tab-switch/runner.cjs` 72f14cbb34e209d86c6d0e780826b3c604114185c0aaa810443979521cfe16a5
- `tab-switch/t20-g098-background-return.raw.json` a9159f8d21a84720890444e7cff12ff268dd5957c5058f662e9d3ae3ee944ee5
- `tab-switch/t20return-d2917f68-browser.json` 24f3cbdb4e47d3061f00f2d5e03363c235baf3821902b7ffcd68c7053d17cd63
- `tab-switch/t20return-d2917f68-runner.log` 8b63b1589ac7d215318e870de85d23552e89769b7a04da3f1cc3fd339ef8a455
