# 第 16 回 c215e062 切頁：Claude 本機自動化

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
| G098 連續返回 | 5051.6（一段；畫面影格跨 5048.6） | ended 在 hidden（169.55 s）發生，返回（181.76 s）才出現提示，關閉後 4.3 ms 進 Q101，75:00，droppedSamples 0 |
| G098 提示中再切走 | 5053.4（1520.3 + 3533.1，再切走一次） | 提示 181.77 s 出現，183.29 s 切走，191.31 s 返回，194.84 s 關閉，關閉後 6.4 ms 進 Q101，75:00；背景 8.0 s 未計入 |
| G001 播放中切走約 12 秒 | 不適用 | 切走時倒數 78:56，返回 78:55；原檔游標 11.87 → 23.89 秒，繼續播放（約 +12.0 s）；無額外 play／pause／seek／rate 事件 |
| G001 手動暫停後切走約 12 秒 | 不適用 | 倒數 78:53 不動，游標 26.40 秒不動；返回沒有自動播放，手動繼續才播放 |

「pause」事件在 ended 同一毫秒出現，屬於音檔自然播完；G001 沒有其他音訊命令。

## SHA-256
- `build-evidence.json` 8b17d8f8c4c46b785de6bb628f2d91258b4936c1c7e9c284ea91ab06d13bbd6b
- `last-group-evidence.json` 12c57d6e8449e08dad4df814f12306a891afa20c52d23ec024a3f53fa8222ba7
- `runner.cjs` 0f97dac3ad350153aac68113177ef2bc1309642347edbbd9f409aa954bd12ef8
- `t16-g001.raw.json` 6a3885a083c8bdb91f32a0ab9789232fd91e673e3e2f35e8b01e4e9e4b62e24e
- `t16-g098-continuous-return.raw.json` b72d66ee87d1e0ecd03a95c83ea9bcc4ae5a459604bdc61d7081332754aa3234
- `t16-g098-rehide.raw.json` 6fbd6c787591bc10833f05db7f872a02a79b05406102e2b73b0d2fae0e675cfe
- `t16g001-browser.json` 72f6387b653bb43f770476536368c0ea03512be40f331eb819b0b8e8fc4c644a
- `t16g001-runner.log` ab31b320bfe53ab9072b0e5a197f1b4a4c3b422785fa9e3d0decec474c25b2fc
- `t16rehide-browser.json` 1a2b4d613c86eb9fc6bb2dc1cd3aa63e7894a932c34663dcbaed2577dde45081
- `t16rehide-runner.log` 0a2281b66a85339409c557801cacdcbcf1c7ff16c0d96f0e897eb94021ae98bf
- `t16ret-browser.json` ced55e07ee403e9a89a3b0de7c79cdff0c366b02db7cc4ee6777551c71701588
- `t16ret-runner.log` ef1fc0b90cf8bb82a4ee32d933bec07d09b016ddf99d52189ad3f358129f9125
