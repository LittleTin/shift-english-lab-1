# 最後一組在背景播完：業主手動測試（2026-12-03）

- 操作：業主在 Windows Chrome（同前次的測試用設定檔）手動操作 last-listening-qa.html（建站版本見 owner-last-group-build-evidence.json、owner-last-group-evidence.json）。Claude 只讀紀錄。
- 原始紀錄：owner-last-group-2026-12-03.raw.json，由測試頁 localStorage 的內容經本機伺服器原樣寫檔，未經謄寫；SHA-256 44f5f86dbf80cd9c52f15bc44c34d80d9c3b11b346a954c48826a001ef580fa8，341 筆。Claude 之後的分析由這個檔計算。
- 結果（由 raw 檔計算）：
  - G098 全程 1×，無 seek／rate 事件。游標 145.754 秒切出，保持 hidden 30.753 秒；可信 `ended` 在 160.6935 秒、hidden 狀態（計畫 160.7115 秒，差 -0.018 秒，不代表 2 秒容差）。
  - 切出到 ended 的 25 筆樣本游標單調前進，hidden 期間倒數停在 0:33；ended 後 15.799 秒切回。
  - 切回前沒有出現到期提示；切回後 945 毫秒顯示提示，提示期間全程 visible，標題為 "Listening · Time is up"。
  - **提示從出現到關閉的紀錄時間是 4,998 毫秒**，比五秒少 2 毫秒；關閉後 8 毫秒到 Q101，計時 75:00。原因看程式：`showFormalExpiryNotice` 先設定 `until=now()+5000` 與 `setTimeout`，再開啟提示，所以實際顯示時間會略少於 5 秒。這不是由測試推論的通過與否，請依準則判定。
- 其他：切出前業主另切換分頁三次（26、81、122 秒處；音檔都續播，倒數也停），最後又在閱讀頁切換一次，都不算在本案例內。iPhone Safari 仍未驗。
