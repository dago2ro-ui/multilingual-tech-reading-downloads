ストーリーで学ぶ Pythonと技術英語 入門編｜第1巻 教材ファイル v0.3
著者：ダーゴ二郎
シリーズ：国際ITサークルの技術読解ノート 第1巻

【利用条件】
本教材は無料でダウンロードでき、個人学習のための実行・改変が可能です。教材一式の転載・再配布・転売は許諾していません。詳細はLICENSE.txtを確認してください。第三者素材の条件や法令により認められる利用は別途適用されます。

【使い方】
1. ZIPを「すべて展開」し、展開したフォルダ全体をドキュメントなどの分かりやすい場所にコピーして学習用とします。元のフォルダは残します。ZIP内から直接実行しないでください。最初は学習用フォルダ内の prep/practice.py を開きます。
2. 書籍の話・節・巻末の番号に対応する .py を、下の対応表または exercise_index.csv で探します。
3. Thonnyの「ファイル → 開く（File → Open）」で .py を開き、F5で実行します。
4. Shellの結果を、同じ場所にある .expected.txt と比較します。Thonnyの実行案内（%Run等）は見本には含まれません。
5. コードを変更して試すときは、手順1で用意した学習用コピーの中の .py を編集します。配布時のコードやCSVは上書きしなくても、完成版を使って演習できます。

【CSV・Excelを使う演習】
第7・8話、巻末A-07では、Pythonファイルと指定のCSVを同じフォルダに置いたまま使います。
第7話：ep07/step02_03_06（四人分）と ep07/step06_check（入力不備を含む七行）は別データです。
第7話の requests.xlsx は、ExcelからCSVを保存する練習用の入力例です（Pythonが直接読むのは requests.csv）。四人分の回答の表で、Valeriaの部数は空欄です。
第8話：ep08/step03（四人分）、ep08/step05_06（入力不備を含む練習データ）、ep08/step07（更新後の最新回答）を区別します。
第8話の ep08_final.py は第6節と第7節で同一のプログラムです。CSVだけが異なり、確定分の合計はそれぞれ6部と16部です。
CSVはUTF-8（BOM付き）で保存しています。コードはBOMなしのUTF-8です。

【実行結果について】
・.expected.txt は実行結果の見本です。空の見本ファイルは何も表示されないことを表します。
・step06_starter.py などの starter は変更前の練習用です。完成例と同じ結果にならなくても異常ではありません。
・第6話第3節の step03_value_error.py は意図的にValueErrorを起こす教材です。Tracebackのパスや行番号は環境により変わるため、見本には最後のエラー行だけを掲載しています。
・巻末A-07.6の a07_cwd.py は、現在の作業フォルダを確かめる補助ファイルです。見本は書籍のWindowsパス例であり、PCによって異なる表示になります。
・巻末A-07の10列CSVの例は、実際には辞書1件を1行として表示します。書籍では読みやすいように折り返しています。
・巻末Bの完成コードは appendix/B にまとめています。同じ完成例を参照する本文・巻末Aの演習は、対応表から開いてください。
・教材中の参加者名・回答数は架空の学習用データです。実際のデータに適用する場合は入力の前提を確認してください。
・PythonやThonnyのインストーラーは同梱していません。Thonnyは公式サイト https://thonny.org/ から入手してください。

【演習ファイル対応表】
準備編 第4節 基本：prep/practice.py
準備編 第4節 変更後：prep/practice_changed.py
第1話 第2節：ep01/ep01.py
第1話 第3節 既定値の省略：ep01/step03_default_none.py
第1話 第5節 基本：ep01/step05_get.py
第1話 第6節 練習用：ep01/step06_starter.py
第1話 第6節 完成例：ep01/step06_complete.py
第2話 第2節：ep02/step02.py
第2話 第4節：ep02/step04.py
第2話 第5節：ep02/step05.py
第2話 第6節 練習用：ep02/step06_starter.py
第2話 第6節 完成例：ep02/step06_complete.py
第3話 第2節：ep03/step02.py
第3話 第4節：ep03/step04.py
第3話 第5節 練習用：ep03/step05_starter.py
第3話 第5節 完成例：ep03/step05_complete.py
第4話 第2節：ep04/step02.py
第4話 第4節：ep04/ep04.py
第5話 第2節：ep05/step02.py
第5話 第4節：ep05/ep05.py
第6話 第2節：ep06/step02.py
第6話 第3節 正常例：ep06/step03_valid.py
第6話 第3節 意図的エラー例：ep06/step03_value_error.py
第6話 第4節：ep06/step04.py
第6話 第6節：ep06/step06.py
第7話 第3節：ep07/step02_03_06/ep07_rows.py
第7話 第6節 四人分：ep07/step02_03_06/ep07_counts.py
第7話 第6節 入力不備の確認：ep07/step06_check/ep07_check.py
第7話 第6節 四人分で再実行：ep07/step02_03_06/ep07_check.py
第8話 第2節：ep08/step02/ep08_one.py
第8話 第3節：ep08/step03/ep08_build.py
第8話 第5節：ep08/step05_06/ep08_validate.py
第8話 第6節：ep08/step05_06/ep08_final.py
第8話 第7節（同一コード・最新回答）：ep08/step07/ep08_final.py
A-01.6 既定値0：appendix/A01/a01_default_zero.py
A-01.6 None：appendix/A01/a01_none.py
A-02.2：appendix/A02/a02_in.py
A-02.6：appendix/A02/a02_not_in.py
A-03.2：appendix/A03/a03_conditions.py
A-03.6：appendix/A03/a03_two_if.py
A-04.2：appendix/A04/a04_list.py
A-04.6 dict：appendix/A04/a04_dict.py
A-04.6 keys：appendix/A04/a04_keys.py
A-04.6 values：appendix/A04/a04_values.py
A-04.6 items：appendix/A04/a04_items.py
A-05.2：appendix/A05/a05_zero.py
A-05.6 print：appendix/A05/a05_show_zero.py
A-05.6 return：appendix/A05/a05_get_zero.py
A-06.2：appendix/A06/a06_basic.py
A-06.6 例1：appendix/A06/a06_outer.py
A-06.6 例2：appendix/A06/a06_inner.py
A-07.1 10列発展：appendix/A07/a07_rows10.py
A-07.2 開閉：appendix/A07/a07_open.py
A-07.2 例外：appendix/A07/a07_exception.py
A-07.6 作業フォルダ確認（Shell入力例と同じ2行）：appendix/A07/a07_cwd.py
A-08.1：appendix/A08/a08_update.py
A-08.2：appendix/A08/a08_keys.py
A-08.5：appendix/A08/a08_duplicate.py
A-08.6 基本：appendix/A08/a08_total.py
A-08.6 変更後：appendix/A08/a08_total_updated.py
B-01 既定値0：appendix/B/b_01.py（参照：第1話 第5節）
B-03.1 0部の誤判定：appendix/B/b_03_1.py（参照：第3話 第4節）
B-03.2 Valeria：appendix/B/b_03_2.py（参照：第3話 第5節／A-03.7）
B-03.3 Emily：appendix/B/b_03_3.py（参照：第3話 第5節）
B-03.4 Guest：appendix/B/b_03_4.py（参照：第3話 第5節）
B-04.1 辞書を直接たどる：appendix/B/b_04_1.py（参照：第4話 第5節）
B-04.2 順番変更：appendix/B/b_04_2.py（参照：第4話 第6節）
B-05.1 forと関数：appendix/B/b_05_1.py（参照：第5話 第5節）
B-05.2 0部の案内変更：appendix/B/b_05_2.py（参照：第5話 第6節）
B-05.3 Guest追加確認：appendix/B/b_05_3.py（参照：第5話 第6節）
B-05.4 別の辞書：appendix/B/b_05_4.py（参照：第5話 第7節 問6）
B-06.1 0部：appendix/B/b_06_1.py（参照：第6話 第2節）
B-06.2 変換成功：appendix/B/b_06_2.py（参照：第6話 第4節）
B-06.3 最初を3：appendix/B/b_06_3.py（参照：第6話 第6節）
B-06.4 twoを最後へ：appendix/B/b_06_4.py（参照：第6話 第6節）
B-A03.1 elifに変更：appendix/B/b_a03_1.py（参照：A-03.6）
B-A04.1 Guest先頭：appendix/B/b_a04_1.py（参照：A-04.6／A-04.7）
B-A05.1 print省略：appendix/B/b_a05_1.py（参照：A-05.6（出力なし））
B-A06.1 入力変更：appendix/B/b_a06_1.py（参照：A-06.2）
B-A06.2 入力変更：appendix/B/b_a06_2.py（参照：A-06.2）
B-A06.3 入力変更：appendix/B/b_a06_3.py（参照：A-06.2）
B-A06.4 三つの入力変更：appendix/B/b_a06_4.py（参照：A-06.6）
