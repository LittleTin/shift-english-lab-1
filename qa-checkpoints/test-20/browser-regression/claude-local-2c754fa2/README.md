# 第 20 回候選站（main 53868705＋音檔 2c754fa2）：Claude 本機自動化

2026-12-04（UTC+09:00）20:09–20:21，在業主電腦上以自動化腳本跑。不是業主手動測試，也不是 dot VM 的測試。採用方式是業主先前核准的「Claude 本機＋DevTools 啟用分頁」（核准範圍含第 18–20 回）。dot 的 README 註明這是 G065 裁決前的暫定建站；若之後只換 G065，請依 dot 的說明比對後只補驗受影響的部分。

- 建站：dot 工具 `d04a1db1`（`core.autocrlf=false` 取出），題庫鎖 `4303eef6`（t20-q-lock-v2），音檔 `2c754fa2`，建在新的空資料夾、埠 8901–8907。`build-evidence.json`、`last-group-build-evidence.json` 與 `expected-core.json`、`expected-last-group.json` 逐項相同。
- 瀏覽器：Chrome 158.0.8127.89，獨立暫存設定檔、非無頭、視窗在螢幕外、`--mute-audio`，未登入。音檔真實解碼播放、原速。每案一個新設定檔、一個埠。
- 切頁：DevTools HTTP `/json/activate/<分頁>`；受測分頁隱藏期間沒有 CDP 連線。`visibilitychange` 都是 `isTrusted=true`。點擊用 `Input.dispatchMouseEvent`。原始紀錄由見證分頁原樣存檔。開頭 2.6–4.2 秒的一次 hidden／visible 是開見證分頁造成。
- 同時執行：這幾案和兩份 75 分鐘閱讀到期在同一台電腦上同時跑。
- 腳本與第 19 回相同（`../../../test-19/browser-regression/claude-local-b22d67dd/`）。

## 切頁（`tab-switch/`）

| 案例 | 讀數 |
|---|---|
| G001 播放中切走 12.0 秒 | 音檔 11.865 → 23.883 秒，續播。倒數切走時 83:13，0.85 秒後更新為 83:12（整秒顯示的進位），之後整段隱藏期間不動，返回後才繼續。沒有額外 play／pause／seek／rate 事件，rate 1 |
| G001 手動暫停後切走 12.0 秒 | 音檔 26.397 秒不動，倒數 83:10 不動；返回後 2.5 秒內沒有自動播放。手動繼續從 26.467 秒起 |
| G098 在背景自然播完 | `ended` 在 hidden 發生；返回後才出現提示。`verify_foreground_witness.py`：前景 **5,052.0 ms**（一段，166,229 → 171,281），關閉後 6.8 ms 進 Q101，75:00，`droppedSamples` 0 |
| G098 提示中再切走 8.0 秒 | 提示兩段前景 1,560.7＋3,490.9＝**5,051.6 ms**，牆鐘 13,068.4 ms；背景不累計；關閉後 5.8 ms 進 Q101，75:00（`--require-rehide` 通過） |

## 重整（`reload/`）

播放到 54.871 秒時重整：重整後程式還原到 54.897 秒（`seeking`／`seeked` 各一次）、暫停、倒數 82:30；6 秒後仍不動、沒有自動播放。手動按播放後從 54.898 秒續播，第 1 組自然播完（91.021 秒），9 ms 後第 2 組從 0 秒開始播放。同一場 session，沒有多一筆成績（`sessions` 空、`attempts` 0）。

## 一般練習圖表 320 px（`chart-320/`）

Section Practice → Listening，視窗 320×640（內容寬 305）。dot 清單上的 Q041、Q065、Q083、Q089、Q098 五張圖一次跑完。

- 五張圖原寸都是 840 px，圖表區 223 px 寬、可橫向捲動；頁面本身沒有橫向溢出（root 305／305）。
- 觸發式滾輪橫移 180 px 後：選 A、改選 B、同組下一題選 C，圖表都保持展開、位置仍是 180。
- 換到下一組時圖表是收合、位置 0；回到第一組也是收合、位置 0，答案保留。手動收合後再作答，保持收合。
- 抽查截圖：`*-panned.png`。

未涵蓋：作業系統層級點分頁列、實體 iPhone Safari、慢載入與斷線、複製分頁。75 分鐘閱讀到期另補一份。

## SHA-256
- `build-evidence.json` 6df021c26376a668864fbf36c9c775a43a4627aa3b62cb1f19b3f7f5541284fe
- `chart-320/chart320.cjs` 7c8300b91221179639791e1338eb3507b3baafc309d62c30fa16effc9b103f68
- `chart-320/q041-q065-q083-q089-q098-browser.json` 8be18f1f873861eee308b2c1de992ffa04777b4d5383528f23e3fdebd08ef67d
- `chart-320/q041-q065-q083-q089-q098-runner.log` 4c1465b03627bec801b088268b8b848d98c2279d69d5868d18de4918b2230fc4
- `chart-320/q041-q065-q083-q089-q098.json` fad15cdf3f01b54bb1c97eb42cabfb321a263004948607506b4136ff10329a94
- `chart-320/test-20-chart320-t20-q041-panned.png` db76610c0f69fc01301d0528da3d7c3e35d57b5ba0825c3c74260dc7c8640881
- `chart-320/test-20-chart320-t20-q065-panned.png` 774f71efd4121729018fe271c1c7a76662bb080822303e5b089a63e443f956fa
- `chart-320/test-20-chart320-t20-q083-panned.png` 62fd04c655025c970731bc8e7e17c0404e736c17aab568db0918f101432157e2
- `chart-320/test-20-chart320-t20-q089-panned.png` 20d4d8114a04e6f50e0b54a754520851fa4a4f08bca8aa23b7a58db4dfe6910c
- `chart-320/test-20-chart320-t20-q098-panned.png` 4b38f8814d1b2ea9efc52e13050122c5feb90ccfc5b4f6930b1561ae314000b2
- `last-group-build-evidence.json` 04cbe42cc221ec972146f0f9675d20fe50b996cf59432fde19d32ae420fbc7c7
- `reload/extra.cjs` b52e00ba82b6450067b9b123f7a4023ab4f0bb287ae87c094c7cabe8201f154b
- `reload/lib.cjs` eac35b9d1c18610a3401f65817e6175f7c2abd309133291c782a0efb14e28e04
- `reload/t20-reload-after.raw.json` 58e18cc54855d1749fa015bb2fb76495f52a0766121d965795da8875b44c773a
- `reload/t20-reload-before.raw.json` 234500f7c997521c906272f4f4ba35bf38fd4b60962c3fd0744f3b9b438b6888
- `reload/t20-reload-browser.json` 7e04e8c0926497b0d79bd004b5490da26907e8f23a2de40d8a29b02855b67db7
- `reload/t20-reload-runner.log` ff3b9f75b6aa380a4af0a64bbbb72aca7e74ffb013b6c61e05f6175bb161fde3
- `tab-switch/runner.cjs` 72f14cbb34e209d86c6d0e780826b3c604114185c0aaa810443979521cfe16a5
- `tab-switch/t20-g001.raw.json` f9cbc0af85e3a2a464b810109868ee6c978da907d1da51d099645f637477171a
- `tab-switch/t20-g098-background-return.raw.json` 4bd1dacfa939e6b14cabaae72b359ac178b8a9c7570279a421a6218d6e728d00
- `tab-switch/t20-g098-rehide.raw.json` b9f8ef0e9c9955cf8b48d81d298d50844c17c5322004465b0a44f44a66a5ea8d
- `tab-switch/t20g001-browser.json` a033b6bb2ecb4b0575ac949d7f6d04de3c80a54e223b5e99ad0a2069aa7de59e
- `tab-switch/t20g001-runner.log` d56743498c2b2bf1007c76dec315aa3eafceb5fad6721e0cd3c32a9e5ced15db
- `tab-switch/t20rehide-browser.json` f2e7f59472a5cab796e1966dc5708d111c8cc4c37010c3d5cc35e97183409f9a
- `tab-switch/t20rehide-runner.log` 773e53b3e0ce83bf3b38b79d08d8d0a01f96b2cd907618cc2bc42c322f10f09b
- `tab-switch/t20return-browser.json` 307275d16b1202564f2052ccb1b4355ab00e8964238b5ffd115e022fcb1dfb2e
- `tab-switch/t20return-runner.log` bf44596cf229685254b544e90d73ab7a0c3c91176273faf15b8e452b5c4cb570
