# 第 17 回 v2：私有原生瀏覽器候選站

本包釘選前端 `49664a73`、出題鎖 `2bf855d8`、原始 v1 錄音及已收 G050 補錄。它只在本機建立測試站，不寫入 Git 工作目錄、不登入、不發布、不呼叫 TTS。前 15 回的目錄與題庫納入相容檢查，**其他回的音檔不含在本包**。這個前端釘選只供已有證據重現；發布前仍要以最新 main 為基礎重建。

需 Git、Python 3.12+、在 PATH 的 ffprobe。從儲存庫工作目錄執行：

```sh
git fetch origin main work-reading-qa
python qa-checkpoints/test-17/browser-regression/build.py --repo . --out ../shift-t17-native-qa
python qa-checkpoints/test-17/browser-regression/serve.py --site ../shift-t17-native-qa --port 8773
```

使用一個新的埠及全新無痕／測試 Chrome 視窗。成功基準：200 題、54 組正式聽力、454 frames、4,701.806 秒、108 個獨立 Opus。建站會檢查 `expected-core.json` 的六個檔案雜湊；實測另保存 `/_qa/build-evidence.json`。伺服器只綁 127.0.0.1，實測 Ogg `Range: bytes=0-63` 為 206。

## 從實際使用入口確認

- **首頁與閱讀**：在 `/` 開 **Clear Signals, Better Choices → Reading Practice**。檢查 Q143–146 ↔ Q147–…、Q174–175 ↔ Q176–180、Q176–180 ↔ Q181–185，Previous 回到該組首題。Q176–200 五組的英文文件標題依序各一次，作答前不顯示繁中；交卷後從題解確認原文、繁中標題、選項及選答。同一瀏覽器的 full test 進入閱讀後再抽查一組。
- **320px 與圖表**：開 `/_qa/mobile-320.html`。用 Listening Practice 找 G068／G089／G095，確認展開大圖為各自區塊可捲動，不拖動整頁；關閉後題目仍可作答。閱讀組與其按鈕也應不橫向溢出。如有截圖，標明題號、寬度與模式。
- **練習聽力**：G050、相鄰 G047／G053 按播放、暫停、接續及重播，確認選別組總是播該組的 practice 檔、從 0 起播、不夾到舊組。G050 應使用 c2a6e307 重交版。核對題號、UUID、播放器 src 和時間。
- **正式聽力**：在 `/visibility-qa.html` 走 Full Test，G001 從零開始、1×且不能快轉；不計分示範圖出現再消失。自然接 G002，途中可重整後手動 Resume，從已保留位置而非從零開始，再到下一組。留 console 錯誤與該次原始紀錄。
- **最後一組**：另外用新的無痕視窗或埠開 `/last-listening-qa.html`。按 Prepare final listening group，再 Start Formal Listening；專用副本只選擇初始 G098，音檔由零自然播放，不作快速 seek。自然播完後保持前景，提示滿 5,000 ms 才到閱讀 Q101、75:00。若也要驗背景，必須用滑鼠在真實 Chrome 分頁列切換，待 ended 後再回。測試後在 `/_qa/witness.html` 點 Download raw witness JSON，另附 `/_qa/last-group-build-evidence.json`。已知 49664a73 二次切出時可能提前關閉提示尚另案處理；此包不能替代修正後下一次驗收。

手機寬度、iPhone Safari、公開站、正式讀回是不同證據。這份工具本身不宣稱原生測試通過、整回鎖定或發布。
