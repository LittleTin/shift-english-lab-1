# 第 19 回候選站（main 43c5576a＋音檔 ed34632b）：G098 背景播完重跑（Claude 本機自動化）

2026-12-04（UTC+09:00）19:43–19:47，在業主電腦上以自動化腳本跑，依 dot `README-retake-ed34632b.md`。不是業主手動測試，也不是 dot VM 的測試。

- 建站：dot 工具 `76dae42d`（`core.autocrlf=false` 取出）以 `--repo` 建在新的空資料夾，並用新埠 8898 提供，沒有沿用舊站。`build-evidence.json` 與 `expected-core.json`（新 test-19.js `da3d6f64…`、test-19.json `575666ce…`）逐項相同；`last-group-build-evidence.json` 與 `expected-last-group.json` 相同。G074 正式／練習檔已換成新檔，G098 正式檔與舊站相同（`16595686…`）。
- 瀏覽器與方法同 `../claude-local-b22d67dd/README.md`：Chrome 158.0.8127.89、獨立暫存設定檔、非無頭、螢幕外、靜音、原速真實解碼；DevTools `/json/activate` 切頁，隱藏期間沒有 CDP 連線；runner 與該次相同。

| 案例 | 讀數 |
|---|---|
| G098 在背景自然播完 | 130.42 秒時切走；`pause`／`ended` 在 hidden（151.39 秒，音檔 142.546 秒）；返回（166.28 秒）5 ms 後才出現提示。`verify_foreground_witness.py`：前景 **5,052.2 ms**（一段，166,283.4 → 171,335.6），關閉後 6.2 ms 進 Q101，75:00，`droppedSamples` 0 |

其他案例（G001 兩種切頁、提示中再切走、重整、320 px 圖表）與 75 分鐘閱讀到期維持原建站 `80fba430`／音檔 `b22d67dd` 的紀錄，不改標成這次建站的結果。

## SHA-256
- `build-evidence.json` 36c06902de512d76bc1d29076a07e2f64e911f723e6cf8128ba3a267905fc30e
- `last-group-build-evidence.json` c3f06d0f577f73e49cd040d948928ba936a8180bd608f22d8aeb0195d664bb48
- `tab-switch/runner.cjs` 72f14cbb34e209d86c6d0e780826b3c604114185c0aaa810443979521cfe16a5
- `tab-switch/t19-g098-background-return.raw.json` 1f5b45baea739e3c1f9e4b71f3fb69f016228501896f927f77899082da641cbd
- `tab-switch/t19return-ed34632b-browser.json` b1610a5e18f9c32a8be650029e4dfe853e2ab2c1ca5b9fc57bf62922cc72c28c
- `tab-switch/t19return-ed34632b-runner.log` 189944ec8b6b1b32701e00b4f98c559c167b2923195e9114d0e7d70aac382cb9
