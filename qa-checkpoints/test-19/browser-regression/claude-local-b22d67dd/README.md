# 第 19 回候選站（main 43c5576a＋音檔 b22d67dd）：Claude 本機自動化

2026-12-04（UTC+09:00）18:22–18:35，在業主電腦上以自動化腳本跑。不是業主手動測試，也不是 dot VM 的測試。採用方式是業主先前核准的「Claude 本機＋DevTools 啟用分頁」（核准範圍含第 18–20 回）。

- 建站：dot 工具 `80fba430`（以 `core.autocrlf=false` 取出），題庫鎖 `11013482`（t19-q-lock-v1），音檔 `b22d67dd`。`build-evidence.json`、`last-group-build-evidence.json` 與 `expected-core.json`、`expected-last-group.json` 逐項相同；app.js `5bf40ea5…`。
- 瀏覽器：Chrome 158.0.8127.89，獨立暫存設定檔、非無頭、視窗在螢幕外、`--mute-audio`。音檔真實解碼播放、原速。每案一個新設定檔、一個埠，未登入。
- 切頁：DevTools HTTP `/json/activate/<分頁>`；受測分頁隱藏期間沒有 CDP 連線。`visibilitychange` 都是 `isTrusted=true`。
- 點擊：`Input.dispatchMouseEvent`。原始紀錄由見證分頁原樣存檔，未修改。開頭 2.6–4.2 秒的一次 hidden／visible 是開見證分頁造成。
- 同時執行：這幾案和兩份「閱讀到期」、圖表案在同一台電腦上同時跑，時間讀數包含該負載。
- 腳本：沿用第 18 回的 runner；`reload/extra.cjs` 只多一處修正（測驗編號參數可寫 `19` 或 `t19`），流程不變。

## 切頁（`tab-switch/`）

| 案例 | 讀數 |
|---|---|
| G001 播放中切走 12.0 秒 | 音檔 11.878 → 23.897 秒，續播；倒數 78:08 在整段隱藏期間不動，返回後才繼續。沒有額外 play／pause／seek／rate 事件，rate 1 |
| G001 手動暫停後切走 12.0 秒 | 音檔 26.410 秒不動，倒數 78:05 不動；返回後 2.5 秒內沒有自動播放。手動繼續從 26.488 秒起（`play` 事件當下的讀數），倒數照常每秒更新 |
| G098 在背景自然播完 | `pause`／`ended` 在 hidden（151.38 秒，音檔 142.546 秒）發生；返回（166.28 秒）5 ms 後才出現提示。dot 的 `verify_foreground_witness.py`：前景 **5,052.1 ms**（一段），關閉後 4.9 ms 進 Q101，75:00，`droppedSamples` 0 |
| G098 提示中再切走 8.0 秒 | 提示兩段前景 1,605.0＋3,447.2＝**5,052.2 ms**，牆鐘 13,067.7 ms；背景不累計；關閉後 5.1 ms 進 Q101，75:00，`droppedSamples` 0（`--require-rehide` 通過） |

G098 背景播完這案第一次執行時，DevTools `/json/version` 回了空內容，runner 在 0.0 秒就停了（沒有開始測試），18:30 重跑一次，上表是重跑的結果。

## 重整（`reload/`）

播放到 54.868 秒時重整：重整後程式還原到 54.898 秒（`seeking`／`seeked` 各一次，是頁面載入時的還原）、暫停、倒數 77:25；6 秒後仍不動、沒有自動播放。手動按播放後從 54.903 秒續播，第 1 組自然播完（102.696 秒），10 ms 後第 2 組從 0 秒開始播放。同一場 session，沒有多一筆成績（`sessions` 空、`attempts` 0）。

## 一般練習圖表 320 px（`chart-320/`）

Section Practice → Listening，視窗 320×640（內容寬 305）。Q065（G065）、Q068（G068）、Q095（G095），即 840 px 清單上的三張圖，一次跑完。

- 三張圖原寸都是 840 px，圖表區 223 px 寬、可橫向捲動；頁面本身沒有橫向溢出（root 305／305）。
- 用觸發式滾輪橫移 180 px 後：選 A、改選 B、同組另一題選 C，圖表都保持展開、位置仍是 180。
- 換到下一組時圖表是收合、位置 0；回到第一組也是收合、位置 0，答案保留。
- 手動收合後再作答，保持收合。
- 抽查截圖：`*-panned.png`。

未涵蓋：作業系統層級點分頁列、實體 iPhone Safari、慢載入與斷線、複製分頁。閱讀到期（真實 75 分鐘、提示中重整）另補一份。G074 若換成補錄版，這些案例不涉及 G074，不需重跑（播放、計時、可見性程式不變）。

## SHA-256
- `build-evidence.json` 522df2c9912a0b45c05f8e31a61e7dfa918e13fe6807fcfcb6c77c2c044eace1
- `chart-320/chart320.cjs` 7c8300b91221179639791e1338eb3507b3baafc309d62c30fa16effc9b103f68
- `chart-320/q065-q068-q095-browser.json` df634fc7ddac7de541569377f72c7684fa6bb1cac3c344109284c5cef44f35bd
- `chart-320/q065-q068-q095-runner.log` 9e296852490985b6546fd7e9c312a519415ebecce3345090a42b95c3c8440334
- `chart-320/q065-q068-q095.json` 65245e69c2b61d11329ac268a2e6a358e18d8b38a50db0a450180c085125564f
- `chart-320/test-19-chart320-t19-q065-panned.png` 9f179615d0a21d3df0f07104509a4aa406e53d80c12a245ee94b51ed225e7997
- `chart-320/test-19-chart320-t19-q068-panned.png` 00d1187f140ab9c9b8244cb4bb6bf35d72e19dc0b5dffa1c1687d9fb98ba38c5
- `chart-320/test-19-chart320-t19-q095-panned.png` b6c0c4a853409a687e8dde0efe21a4807b7094ad0a1006b656bc8bc28e20b01b
- `last-group-build-evidence.json` c3f06d0f577f73e49cd040d948928ba936a8180bd608f22d8aeb0195d664bb48
- `reload/extra.cjs` b52e00ba82b6450067b9b123f7a4023ab4f0bb287ae87c094c7cabe8201f154b
- `reload/lib.cjs` eac35b9d1c18610a3401f65817e6175f7c2abd309133291c782a0efb14e28e04
- `reload/t19-reload-after.raw.json` 40556fb544b1c605bc440d6a92430aeb06462759b1392c777dbb0527604d083e
- `reload/t19-reload-before.raw.json` e3c8950829064a2865fbedafe600c363121033b5c55cceddf449b67686267a7f
- `reload/t19-reload-browser.json` 3b799b4d3c20b78bfe7f3f62d6ec6a2e78c4faaaa04e3208c55a51caf923dbee
- `reload/t19-reload-runner.log` 1bef23899f8fd3f52fa63f36b83a9cf313506edbc3b777b7f357f17445ffc6d1
- `tab-switch/runner.cjs` 72f14cbb34e209d86c6d0e780826b3c604114185c0aaa810443979521cfe16a5
- `tab-switch/t19-g001.raw.json` f72f7d3602fa2273dc834479425ee72f5433a99e42cec2af865079551a62b517
- `tab-switch/t19-g098-background-return.raw.json` 3b6ed57809d85d4efed9353a241f56fcb84bf4d35d70f25a90f36557fd06d930
- `tab-switch/t19-g098-rehide.raw.json` 3c8b2d8e54edcfb024c071516600e15fccab97464634120e9fb11e772bf0080b
- `tab-switch/t19g001-browser.json` 2a2b73b3e8d68998223fd7108510aea3e7a154d2223c23e104dc0d12799be0b2
- `tab-switch/t19g001-runner.log` 7f5021969b9c2d40f5b1c77109bf486446ee57874d7c12928cfbe99caa122b97
- `tab-switch/t19rehide-browser.json` 4244b6654378b777310003cd960bbbc3fa078ac42fc2676d7664bbf7425989f7
- `tab-switch/t19rehide-runner.log` c5533dbb0008a7703771b20a303719e804f12370de3f59fd15f7e4ff67920e7a
- `tab-switch/t19return-browser.json` ebb0eabb8bc3647018de448ce3f9be5957ce569bfa9a0206ca72212958d0fc8d
- `tab-switch/t19return-runner.log` 32ff8d35331ba2293e3cfa44230d9f7ac69a3cf5d8997739fbef2b89364198a2
