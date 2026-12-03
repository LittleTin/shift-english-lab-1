# 第 18 回候選站（main 692d2f1d）：Claude 本機自動化

2026-12-04（UTC+09:00）01:55–02:05，在業主電腦上以自動化腳本跑。不是業主手動測試，也不是 dot VM 的測試。採用方式是業主先前核准的「Claude 本機＋DevTools 啟用分頁」（核准範圍含第 18–20 回）。

- 建站：dot 工具 `9e57a8dc`（以 `core.autocrlf=false` 取出），題庫鎖 `faab19a9`（t18-q-lock-v2），音檔 `be5caa05`。建站時兩份雜湊檢查都通過，`build-evidence.json`、`last-group-build-evidence.json` 與 `expected-core.json`、`expected-last-group.json` 相同；app.js `e597b8c4…`。
- 瀏覽器：Chrome 158.0.8127.89，獨立暫存設定檔、非無頭、視窗在螢幕外、`--mute-audio`。音檔真實解碼播放、原速。每案一個新設定檔、一個埠。
- 切頁：DevTools HTTP `/json/activate/<分頁>`；受測分頁隱藏期間沒有 CDP 連線。`visibilitychange` 都是 `isTrusted=true`。
- 點擊：`Input.dispatchMouseEvent`。原始紀錄由見證分頁原樣存檔，未修改。開頭 2.6–4.3 秒的一次 hidden／visible 是開見證分頁造成。
- 同時執行：這幾案和「閱讀到期」案、正式站的 headless 檢查在同一台電腦上同時跑過，時間讀數包含該負載。

## 切頁（`tab-switch/`）

| 案例 | 讀數 |
|---|---|
| G001 播放中切走 12.0 秒 | 音檔 11.877 → 23.894 秒，續播；倒數 73:06 停住（切走瞬間顯示仍是 73:07，0.7 秒後更新成 73:06 後不再變），返回後才繼續。沒有額外 play／pause／seek／rate 事件 |
| G001 手動暫停後切走 12.0 秒 | 音檔 26.407 秒不動，倒數 73:03 不動；返回沒有自動播放。手動繼續從 26.468 秒起（`play` 事件當下的讀數） |
| G098 在背景自然播完 | `ended` 在 hidden（144.49 秒）發生；返回（159.38 秒）才出現提示（5 ms 後）。dot 的 `verify_foreground_witness.py`：前景 **5,052.4 ms**（一段），關閉後 7.2 ms 進 Q101，75:00，`droppedSamples` 0 |
| G098 提示中再切走 8.0 秒 | 提示兩段前景 1,558.2＋3,494.6＝**5,052.8 ms**，牆鐘 13,070.8 ms；背景不累計；關閉後 5.7 ms 進 Q101，75:00，`droppedSamples` 0 |

補充觀察（不影響判定，如實列出）：G001 手動繼續後，畫面倒數有約 2.6 秒停在 73:03，隨後每次抽樣補追，到 60.457 秒時顯示 72:58；依音檔進度推算應為 72:57，畫面最多慢約 2 秒、之後縮到約 1 秒。倒數由音檔進度計算，第 16、17 回同案也有約 1 秒的類似落差。音檔位置、作答時間都不受影響。

## 重整（`reload/`）

播放到 54.869 秒時重整：重整後停在 54.892 秒、暫停、倒數 72:24；6 秒後仍不動、沒有自動播放。手動按播放後從 54.893 秒續播，第 1 組自然播完（93.852 秒），8 ms 後第 2 組從 0 秒開始播放。答案與紀錄保留，同一場 session，沒有多一筆成績。

## 一般練習圖表 320 px（`chart-320/`）

Section Practice → Listening，視窗 320×640（內容寬 305）。Q095（G095）、Q098（G098）照清單，另加第 18 回的第三張圖 Q065（G065）。

- 三張圖原寸都是 840 px，圖表區 223 px 寬、可橫向捲動；頁面本身沒有橫向溢出（root 305／305）。
- 用觸發式滾輪橫移 180 px 後：選 A、改選 B、同組另一題選 C，圖表都保持展開、位置仍是 180。
- 換組後圖表是收合、位置 0；回到第一組也是收合、位置 0，答案保留。
- 手動收合後再作答，保持收合。
- 抽查截圖：`*-panned.png`。

未涵蓋：作業系統層級點分頁列、實體 iPhone Safari、慢載入與斷線、複製分頁。閱讀到期（真實 75 分鐘、提示中重整）另補一份。

## SHA-256
- `build-evidence.json` 6a588fe0ba311314126c7a166f69f4e508f7a66d216ca48baf6a1a08cbca200f
- `chart-320/chart320.cjs` 7c8300b91221179639791e1338eb3507b3baafc309d62c30fa16effc9b103f68
- `chart-320/q065-q095-browser.json` 29638b037bca6130785b329554a2e16a6134f8013235e88322f6e71d77fa5d65
- `chart-320/q065-q095-runner.log` e03c33af61a8ef903b3dbe5610468c77c7524c19e05b687702e7c45f403026e0
- `chart-320/q065-q095.json` 36d50ee3ca41988dec4928838625162be16e84c9ed8df0b994be0a6504557d18
- `chart-320/q095-q098-browser.json` 4ec102428827aae39fe291d238bef384dc88ac39969608cd32dca5b7dfdf3485
- `chart-320/q095-q098-runner.log` 60425cf9068ad01686f9657cc9cb30560ab27a3e149275740d972cf0bc7e99dd
- `chart-320/q095-q098.json` d80b23d72b927ffdc1a486b63ffd9d33753301b81cd30cc9f9c6d72684a165a9
- `chart-320/test-18-chart320-t18-q065-panned.png` 50df4ca0bd4a66b9877a4d25bace5121648c76ba35c0e80c00a5ccfc526fe769
- `chart-320/test-18-chart320-t18-q095-panned.png` 2b396c697b8e28d842f77bf6cac858fdbec507939a8958aa037aa6e1334078f7
- `chart-320/test-18-chart320-t18-q098-panned.png` 107670ad9eab044548f8c7f265ae39bfd437e259299fe949c76697bf4029a547
- `last-group-build-evidence.json` 28cb2f05cabb9b87b6924bfb7cf3cbbd0d672708c168f447c5f4b8c49974b179
- `reload/extra.cjs` 131331bfa42ece5dee16002b8cad79dddadc45124605375c5b03558cbe9d08b8
- `reload/lib.cjs` faf90e9f9e48f5272b21e6355dae527d759f49d314836644ef13ae2c8df2624b
- `reload/t18-reload-after.raw.json` 2776fca9001b3368d1f363ac9ad3cf7c71d3625b2eb6cc967f396148cdd1129e
- `reload/t18-reload-before.raw.json` d170d4b0fb91d2b26b44b9baa3f5a66416061ec7d8374b7d1eece42db9e5fcd2
- `reload/t18-reload-browser.json` 346f840cfa663e23e474049a3592fab98135ad1feee9ef5c024d9696dd5ee065
- `reload/t18-reload-runner.log` d65980a8b6a6e86229a7af3829b627d1d79e6713c03f9f391a0a74430a74e85b
- `tab-switch/runner.cjs` 72f14cbb34e209d86c6d0e780826b3c604114185c0aaa810443979521cfe16a5
- `tab-switch/t18-g001.raw.json` 5959ecba0a0504a39e80b1898fd4a79fb051ad655be4388c627ab1f666d8cf81
- `tab-switch/t18-g098-background-return.raw.json` ea7133979a1bd4caa20abcbab2ae4ef259413ebb2c215f3364ff3a6bf5c5ed0e
- `tab-switch/t18-g098-rehide.raw.json` 3f6d71ce02bfcba39449cf4b541bbb559762ac30fc8fbbcdfe248b9c81f0b69f
- `tab-switch/t18g001-browser.json` 0109545acc4199f54addad6c6b2ce527e9936e35b9ab723af378db7f775f9cb5
- `tab-switch/t18g001-runner.log` 2cf9ca0db1a4d3775efa5b218d71d296542b438dff7d678eb3d1805628612ebc
- `tab-switch/t18rehide-browser.json` e91001dd1e289dd641e330ed28b4bc943915e68ac33e5800a19b4239d5c10b34
- `tab-switch/t18rehide-runner.log` e977833bf95d4c91f96c5fb9a09596b6fe4f6b91ad21b40647327a4e995086bf
- `tab-switch/t18return-browser.json` 1b6ed1651c68647407dc81be8e5cbf1eaa333c77ab2c7aa2b9262c7fd150b128
- `tab-switch/t18return-runner.log` e77a1ad40a8c113d6cfc2e87c82562d3cf1adce1105548b3a37bdd3e0ce975ba
