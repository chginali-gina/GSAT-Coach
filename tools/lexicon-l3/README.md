# 字彙帝國 第 3 級（封建時代）題庫工具

- `scripts/F-xx.md`：老師寫的戰役劇本原稿
- `parse_md.py`：把劇本 .md 轉成 JSON（`python3 parse_md.py scripts/F-02.md scripts/F-02.raw.json`）
- `f02_fix.py`：F-02 的補充（結尾旁白英文、閱讀題干擾選項、近義字分開出題、獎勵）
- `themes.py`：大考中心第 3 級 1,085 字分到 20 場戰役
- `story.py`：組出遊戲讀取的 `lexicon-empire-l3.json`
- `export_csv.py`：把題庫匯出成 CSV，方便用 Excel 審稿
