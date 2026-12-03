# 第 17 回 c215e062 切頁：Claude 本機自動化

不是業主手動測試，也不是 dot VM 的原生分頁列點擊，**不宣稱符合 SHIFT-SPEC 第 84 行**；是否採用由業主決定。由 Claude 在業主的電腦上以自動化腳本跑，2026-12-03（UTC+09:00）。

- 建站：dot 工具 `6abc6dd3`，釘 `c215e062`，建站雜湊見同資料夾的 build-evidence／last-group JSON（建站時已與 dot 的基準自動比對）。
- 瀏覽器：Chrome 158.0.8127.89，獨立暫存設定檔（非業主的 Chrome、未登入）、非無頭、視窗在螢幕外、`--mute-audio`。音檔真實解碼播放，原速，沒有尋位。每案新的設定檔與不同的埠，起始 localStorage 為空。
- 切頁方式：Chrome 的 DevTools HTTP `/json/activate/<分頁>`（瀏覽器層級的分頁啟用），不是作業系統滑鼠點分頁列，也不是 CDP 在受測分頁上發的合成事件。`isTrusted=true` 由瀏覽器發出。
- 開始、暫停、繼續的點擊：分頁可見時短暫以 CDP `Input.dispatchMouseEvent` 操作受測分頁，做完就中斷連線。讀取紀錄與存檔只連到見證分頁。受測分頁隱藏期間沒有 CDP 連線。
- 原始紀錄由見證分頁把 localStorage 原樣 POST 到本機檔案，未修改（SHA-256 見下）。開頭約 2.6–4.2 秒的一次 hidden／visible 是開見證分頁造成，與受測內容無關。
- 未涵蓋：作業系統層級的原生分頁列點擊、實體 iPhone Safari、慢速或斷網、複製分頁。

## 結果（dot 的 `verify_foreground_witness.py` 輸出，及事件讀數）

| 案例 | 前景累計（ms） | 其他 |
|---|---|---|
| G098 背景播完 | 5051.6（一段；畫面影格跨 5041.7） | ended 在 hidden（148.82 s）發生，返回（164.77 s）才出現提示，關閉後 5.8 ms 進 Q101，75:00，droppedSamples 0 |
| G001 播放中切走約 12 秒 | 不適用 | 切走時倒數 78:11，返回 78:10；原檔游標 11.88 → 23.90 秒，繼續播放；無額外 play／pause／seek／rate 事件 |
| G001 手動暫停後切走約 12 秒 | 不適用 | 倒數 78:08 不動，游標 26.42 秒不動；返回沒有自動播放，手動繼續才播放 |

## SHA-256
- `build-evidence.json` 3c22e91e08d10a0d7a41ea5f5d7cef6ec75327fabfebe5ea5a762f34216b5e50
- `last-group-build-evidence.json` c4b98aee159e68c20f58b540bb6a01496ba705cfc2d3dbf5e979533cb0c50321
- `runner.cjs` 0f97dac3ad350153aac68113177ef2bc1309642347edbbd9f409aa954bd12ef8
- `t17-g001.raw.json` c9c165096ff3c01b598baefe8cc153541e09cf716ba4170f4bcb4ff016c6cad9
- `t17-g098-background-end.raw.json` e30aa7d51206b9deb9fdcc6e8e739d0087ddcbdfb3637404fde52006da56d2fd
- `t17g001-browser.json` 3b93c4463a215d448eba06e22ab70206a17e4449ac073e95b310c71626e90950
- `t17g001-runner.log` c267619e165151a9d03dc85a85307915c15dc15255d8b9c7ee5fa13b37673ec4
- `t17last-browser.json` 30667ef87ae93cdbc7a8bdd011c11e1de280d4895a96e9c97edd1e2b04474360
- `t17last-runner.log` af3da823f016975924e25b63e65122b2f95e3d8e424c9320233532b851f19c84
