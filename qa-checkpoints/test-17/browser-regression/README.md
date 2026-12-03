# 第 17 回 v2：私有原生瀏覽器候選站

本包釘選前端 `c215e062`、出題鎖 `2bf855d8`、原始 v1 錄音及已收 G050 補錄。它只在本機建立測試站，不寫入 Git 工作目錄、不登入、不發布、不呼叫 TTS。前 15 回的目錄與題庫納入相容檢查，**其他回的音檔不含在本包**。這個前端釘選是本次驗收的底本；發布前仍要以最新 main 為基礎重建。Git 原始播放器 SHA-256 為 `4832e0c129c2f712ddc55e96de29441043a19f9841b24701e866f3b0177bf66b`。候選站只套用先前已審查的三組圖表允許清單；移除後即還原 Git 原始播放器。G098 專頁另附僅用於起跑定位的 QA 啟動器，不修改播放器的計時或切頁邏輯。

需 Git、Python 3.12+、在 PATH 的 ffprobe。從儲存庫工作目錄執行：

```sh
git fetch origin main work-reading-qa
python qa-checkpoints/test-17/browser-regression/build.py --repo . --out ../shift-t17-native-qa-c215e062
python qa-checkpoints/test-17/browser-regression/serve.py --site ../shift-t17-native-qa-c215e062 --port 8780
```

使用一個新的埠及全新無痕／測試 Chrome 視窗。成功基準：200 題、54 組正式聽力、454 frames、4,701.806 秒、108 個獨立 Opus。建站會檢查 `expected-core-c215e062.json` 的六個檔案雜湊及 `expected-last-group-c215e062.json` 的三個雜湊，並保存 `/_qa/build-evidence.json` 與 `/_qa/last-group-build-evidence.json`，不要混用舊版。伺服器只綁 127.0.0.1，實測 Ogg `Range: bytes=0-63` 為 206。

## 從實際使用入口確認

- **首頁與閱讀**：在 `/` 開 **Clear Signals, Better Choices → Reading Practice**。檢查 Q143–146 ↔ Q147–…、Q174–175 ↔ Q176–180、Q176–180 ↔ Q181–185，Previous 回到該組首題。Q176–200 五組的英文文件標題依序各一次，作答前不顯示繁中；交卷後從題解確認原文、繁中標題、選項及選答。同一瀏覽器的 full test 進入閱讀後再抽查一組。
- **320px 與圖表**：開 `/_qa/mobile-320.html`。用 Listening Practice 找 G068／G089／G095，確認展開大圖為各自區塊可捲動，不拖動整頁；關閉後題目仍可作答。閱讀組與其按鈕也應不橫向溢出。如有截圖，標明題號、寬度與模式。
- **練習聽力**：G050、相鄰 G047／G053 按播放、暫停、接續及重播，確認選別組總是播該組的 practice 檔、從 0 起播、不夾到舊組。G050 應使用 c2a6e307 重交版。核對題號、UUID、播放器 src 和時間。
- **正式聽力的播放／暫停切頁（兩次）**：從 `/visibility-qa.html` 走 Full Test，G001 從零開始、固定 1×。用滑鼠點 Chrome 原生分頁列切到 `/_qa/witness.html` 約 10 秒再回。播放中的原檔游標可繼續，倒數不扣隱藏；另按 Pause 後再切一次，游標和倒數都停，回來不自動播，只手動按 Resume。兩次切頁期間不可有網站發起的 play／pause／seek／restart。若 Chrome 自行阻播，紀錄並確認手動原位續播，勿宣稱為網站發出的命令。
- **最後一組在背景完播**：另用隔離的測試會話開 `/last-listening-qa.html`，按 Prepare final listening group，再 Start Formal Listening。G098 自然從零起播（長約 139.952 秒），不尋位。約 2:08–2:15 切到原生見證分頁，留在背景至少 20 秒再手動回；可信 ended 必須在 hidden，回來前無提示，回來後連續前景滿 5,000 ms，才能進 Q101、75:00。這回不另增加提示期間二次切走（在 T16 驗共用計時器）。
- **閱讀時間到（選做的原生比對，不列入這次五組手動見證）**：用隔離會話進入正式閱讀，先答至少一題並保留空白題，再回 Practice Home 或同站其他頁。等原始閱讀期限到達；確認不跳回考試、當頁直接出現 “Reading · Time is up”，提示開啟後至少 5,000 ms 才送出。另在送出前重新整理／開啟，確認答案仍鎖住，提示完整重播且只產生一次成績，空白算錯。請勿用手動修改系統時鐘替代；與可控時鐘自動回歸分別列證據。
- **原始紀錄**：每個試驗在 `/_qa/witness.html` 按 Download raw witness JSON；附 Chrome 版本、該次建站雜湊，最後一組另附 `/_qa/last-group-build-evidence.json`。依證據補驗；`49664a73` 已通過的閱讀、窄版、練習和正式前景結果保留，不把它們當 `c215e062` 背景證據。

手機寬度、iPhone Safari、公開站、正式讀回是不同證據。這份工具本身不宣稱原生測試通過、整回鎖定或發布。

`expiry-regression-c215e062.cjs` 的輸入是 Git 原始播放器（SHA-256 上述），不是加了圖表鉤子的候選版；`expiry-regression-c215e062-t17.json` 保存該次 12 案結果。這組測試使用虛擬時鐘及模擬頁面／儲存，不代替任何上述真人見證。
