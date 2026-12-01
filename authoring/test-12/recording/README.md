# 第 12 回逐組錄音交付

此檔只有與同一 commit 的 `../question-lock.json` 所載 `t12-ed2-q-lock-v1`、三份稿件及交付清單雜湊完全相符時，才能開始錄音。這是出題鎖，不是整回驗收或發布。

- 錄音稿：`manuscript-001-031.json`、`manuscript-032-070.json`、`manuscript-071-100.json`。Q092 正式念題以現行稿為準，不使用歷史欄位；Q061、Q096 依稿引用對應圖表。
- 音訊：依 `media-intake.json` 的每組正式與練習 Git 路徑共 108 個 Ogg Opus（48 kHz）。稿件相對檔名不是入庫路徑。照每組 `receiptGitPath` 放 54 份收據，不替換稿件、圖片及題組。首尾 2 秒，行間 350 ms，正式 Q001–099 8 秒、Q100 10 秒，之後才是結尾。
- 批次前先跑 [不合成的 SSML 規格核對](recording-source-preflight.md)，不要將平台的預設停頓當成鎖定值。
- 只交付開發分支；不投入 main 或正式網站。收到音檔後另做媒體與候選站終審。
