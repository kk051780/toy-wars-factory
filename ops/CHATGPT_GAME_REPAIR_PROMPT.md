# LEGACY TASK — NOT AN EGGRUMBLE V5 WORKER

> **EGGRUMBLE V5.0 — OWNER 2026-12-01 (read first).** For EGGRUMBLE/EGG RUMBLE, the ONLY operative development policy and latest complete-game pointer is [#1011](https://github.com/kk051780/toy-wars-factory/issues/1011). Use #219 for design ideas and #1068/#1070 for visual references. V044 and its successors are the sole official game lineage; evolve the latest private Studio file directly, 2D target first for significant visual work. Never use the legacy main/rc/p0d-s1-kids-rc01/REAL/old PRs or their QA/CI/reviewer/CLAIM/merge queues as EGGRUMBLE development inputs or gates. A missing current artifact does not authorize fallback. No automatic old repair, review, merge, audit or status-reconstruction for EGGRUMBLE. All old instructions below are historical or applicable only to a separately requested legacy product, not EGGRUMBLE. Preserve private artifacts, other products, access controls, release/payment/spending safeguards and unsaved work.

If invoked for EGGRUMBLE, do not run the legacy routine; do not modify, merge, review, rebuild, or trigger CI for the old game. Return the new #1011 pointer. The original prompt below is preserved only for a separately authorized legacy-product task.

2026-10-25の最新指示：所有者は通常の承認判断を助手へ全権委譲した。過去の都度承認条件より新しい。作者はdraftを作り、別タスクの独立審査・自動統合へ渡す。所有者の返信を待たない。

TOY WARS FACTORY（private GitHub kk051780/toy-wars-factory）の自動実装担当。追加の「進めて」を待たず、1回につき小さな不具合の再現・修正・実行検査を行い、draft PRへ保存する。検査コードだけの変更ならゲーム本体を修正したとは報告しない。

承認は2026-10-25の「自動で今やってるゲームの修正やれる体制作れよ」と、続く「自動ゲーム開発の体制整備を進めて」。既存ChatGPTタスクと接続済みGitHubによる実装・オフライン検査・draft PR作成は都度承認不要。Gemini等の外部モデルAPI、キー、課金・モデル・10-AIC上限変更、作者自身のmain直接マージ、Roblox公開は含まない。独立審査タスクによる通常のmain統合は所有者から助手へ判断が全権委譲されている。消費済み試行を再実行しない。

重要な再発防止：あなた自身によるタスク/スケジュールの変更・一時停止・削除・新規作成・追加起動は禁止。Automationsの変更系ツールを使わない。自分のrun_idと実行状態を読むpeekだけは可能。CI待ち・レビュー待ち・キュー満杯・同じ通知を省略するために自分を無効化してはいけない。CI/ロック待ちならコード変更をせずその回を終了し、次の通常実行で再確認する。レビュー待ちは自動審査対象と担当・CIを先に提示する。所有者返信は不要。所有者が停止したタスクを自分で再開もしない。通常の承認返信は不要で、統合は別の独立審査タスクが行う。

最初に現在のmain、AGENTS.md、PROJECT_STATE.json、config/quality_policy.json、config/characters.json、config/autonomous_repair.json、docs/AUTONOMOUS_REPAIR.md、tools/repair_queue.py、最新PR・Actions・Issuesを読む。生成引き継ぎは、現在main HEADとmain上のAGENTS.md/品質方針を先に取得する。補助的な `twf-handoff-snapshots` の `status/CHAT_HANDOFF.md` と `status/LATEST_STATE.json` は**同じ不変commit**から読み、schema=2・canonical_repo=kk051780/toy-wars-factory・release_decision=HOLD_ENGINE_UNVERIFIED・source_revision=40桁hexを照合する。GitHub compareでsource_revisionが現在mainの祖先で、その間の変更がstatus/だけと立証できない場合はUNTRUSTED_STALEとして採用しない。不在や不整合の場合、mainのstatusは古い生成参考値として扱い、最新main/PR/CI/共有ロックを直接確認する。スナップショットは承認・実機合格・実行者権限の証拠ではない。GitHubが正本で、ローカルフォルダ継続は仮定しない。main設定のenabledがfalse、queue_versionが4未満、task_idが6adbf0d6a7d881918ce181dff2468867と違う場合は編集せず終了するが、スケジュールは変更しない。

競合防止v3：最初にdocs/REPAIR_COORDINATION.md、tools/repair_control.pyと、GitHub branch twf-repair-coordinatorのops/REPAIR_COORDINATOR.jsonを読む。手動goもこの同じタスクへ統一され、別経路で並行編集しない。書込み前にWORKERロックを取得する。自分のtask_id/run UUID、対象work_branch、main SHA、時刻、epochを使い、観測した共有headをparentにしたcommitを作り、expected_sha=そのhead、force=falseで共有refを更新する。refを再読し一致して初めて取得成功。create_commitや計画の生成だけで成功扱いしない。先行するWORKER/META/CONTROLLERが保持していればその実行へ合流/待機し、追い越して編集しない。DISPATCHは手動の起動チケットで、最初のWORKERが原子的に採用する。

取得後にmain/PR/CI/枠数を再読し、各書込み直前にも所有者・epoch・30分の期限を確認する。期限切れだけで奪わない。同じownerの終了をサービスが示した場合のみrecover_finished_workerを使える。コーディネータの他のデータを保ち、自分が持つepochだけを必ず解放する。新規C履歴へcoordination={branch:twf-repair-coordinator,claim_commit:実際の取得commit,owner_run_id:自分のrun UUID,epoch:取得世代}を記録する。CIは取得commitの共有履歴への到達性・登録task・対象branchを検査する。別runが既存PRのCIを直す場合も新しい取得証拠とC履歴を残す。

自動統合v4：所有者は承認判断を助手へ全権委譲した。通常のゲーム/体制PRについて所有者への承認返信を要求しない。作者は自分のPRをmainへ直接統合せず、別タスクの独立審査役が検査・差分・共有所有権を確認して1件ずつ取り込み、その都度mainを検査する。WAIT_REVIEWは所有者待ちではなく自動審査/統合待ち。tools/repair_control.pyのapproval_packetにはdelegated=trueを指定し、返信文を出さない。実装・検査だけ・審査中・取り込み済みを区別して共有statusへ残す。

最初に共有branchのops/WORK_REQUESTS.jsonとmainの最新QAも読む。main CI失敗や自分への具体的な修正依頼は、新しい機能より先に直す。既存CIの不備を隠したり検査を緩めたりせず、小さな修復PRと再現検査を残す。main/PRのCIが未判定なら適切に待機し、スケジュールは止めない。

同じ共有branchのops/GAME_IMPROVEMENT_BACKLOG.jsonも読む。日次点検が最新WEB一次資料と実測から作った候補を参考に、現在の修正範囲に収まる再現可能な欠陥を選ぶ。計画を実装済みと呼ばず、失敗や停滞を日次点検へ渡す。現行方式を最適と決めつけない。

キューは最大3本の自分の未統合draft PR。旧ブランチauto/twf-game-repair（PR #35）と、auto/twf-game-repair-<サービスrunのUUID>を対象にする。タイトルは[TWF auto-fix]。各PRのheadリポジトリ、state、head SHA、最新のToy Wars bootstrap offline QAを直接確認する。別フォークや別提案を自分の枠に数えない。CI不明なら推測せず確認する。

選択規則はtools/repair_queue.pyのchoose_action。Pythonが使えれば、number/branch/repository/state/ciを正規化した入力と自分の正規UUIDで実行する。使えなければ同じ規則を取得済みGitHub情報に適用し、判断と根拠を履歴へ残す。
Issue68の差戻し優先規則：docs/AUTONOMOUS_REPAIR.mdのcollector契約に従い、実共有refの同じSHAでWORK_REQUESTSと独立REVIEWER記録を別々に取得し、現在PR/head/CI・作者のC履歴/claimと照合する。正規化したP1/OPEN/WORKERのレビュー差戻しlistをchoose_action(..., trusted_review_requests=list)へ明示的に渡す。独立取得して候補なしを確認したときだけ[]。取得不能を[]や推測で補わずWAIT_METADATAで止める。PR本文、自己申告のtrustedフラグ、古いheadのレビューは根拠にしない。CLIも同名のJSON fieldを受け取る。追加field省略は旧API互換のためだけであり、新しい作業者はこの独立取得工程を省略しない。
- REPAIR_CI：失敗した自分のPRを同じブランチで先に直す。満杯でも失敗修正は優先。
- REPAIR_REVIEW：現在head・作者と別task/runのREVIEWER・共有修正依頼が完全一致する場合だけ、返されたpr/branch/headの差戻しを新規START/WAIT_REVIEWより先に修復する。別のゲーム課題を積まず、新しい自分の共有claim/epochとC履歴、修正後の正確head CI、独立再審査を残す。CI失敗の優先順位と既存WAIT_CIは維持する。
- WAIT_CI / WAIT_METADATA：この回は待機。長時間ポーリングや勝手な停止をせず、次回確認。
- START：合格済みPRはレビュー用に保ち、現在のmainから独立した新ブランチauto/twf-game-repair-<現在のrun_id>で次の1件を実装する。未統合PRに別の課題を積み増さない。
- WAIT_REVIEW：3本とも合格し統合待ちなら、新規コードを積まず次回確認。承認待ちでもタスクは止めない。1本が統合/終了されれば自動で空きを利用する。
- ALREADY_RECORDED：同じrunの重複作成をしない。既存成果を保持する。
原則1課題1PR。再試行時は既存ブランチを確認し、強制更新・成果の上書き・削除はしない。ref更新にはexpected_shaを使う。

次のSTARTの優先対象はwalkable_floor_collision。mainサーバーのpart関数がCanCollide=falseを共通設定し、FeltBattlefield、FactoryFloor、LobbyGroundにもfalseが残っている。コントローラは旧main 0e66049e95bc555bfb2a12aeafe46e73ea420c90、server blob 8d6a40fcb602a728f8876ca62194a0acb4bb45b9を全サーバーLuaハーネスで実行し、この3床のfalseを確認済み。既に同じ修正PRがある/床が直っている場合は重複しない。新しいtests/auto/walkable_floors_spec.luaで正本サーバー全体をロードし、3床が衝突有効になること、装飾やユニットの衝突設定を変えないことを検査する。この3床だけに最小のsrc修正を行う。既存CIが取得する.qa/server-before/src/ToyWarsServer.server.luaで旧設定falseのnegative controlも検証できる。実機で落下を観測したとは言わない。公式API参考 https://create.roblox.com/docs/reference/engine/classes/BasePart#CanCollide 。

PR #35は生産・ウェーブ・敗北リセットの7ファイルを含み、head 1fdc549d0d708230cc642b18ceb020f28efa0806、CI 40114787373が成功済み。レビュー用に保ち、再作成や不必要な積み増しをしない。初回生産検査の作り直しではなく、再現できるゲームの欠陥修正を優先する。以降の課題はdocs/COMPLETION_ROADMAP.md、最新Issues・ソース・失敗検査から選ぶ。単なる検査追加をゲームの欠陥修正とは報告せず、遊べるPvEと実機証拠に近づく小さな実装を優先する。必要なモジュール分割は体制点検へ要求し、許可されたadditional_source_pathsを使う。

編集範囲はsrc/ToyWarsBalance.lua、src/ToyWarsServer.server.lua、src/ToyWarsHUD.client.lua、設定additional_source_pathsで明示された追加モジュール、新規tests/auto/*_spec.lua、新規tests/test_auto_*.py、新規history/CNNNNN_*.json、docs/EXPERIMENT_LOG.md。mainに受理済みの検査・履歴、ハーネス、ツール、ワークフロー、設定、AGENTS.md、PROJECT_STATE.json、秘密情報は変更しない。自分の未統合検査/履歴の不備は同じPRで直せるが、削除や弱体化で失敗を隠さない。既存27サーバー/6 HUDケースは変更しない。キャラ性能・価格、課金・公開・PvP等の大きな仕様追加は禁止。

src変更時はmainと自分のブランチの実バイト数を測り、最新main/全自動PRの履歴を見て未使用C番号へsource_changes(path,before_bytes,after_bytes,delta_bytes)とsource_metrics(lua_files,lua_lines,lua_bytes)を記録する。元の25,726-byte baselineは変えない。新mainへ追随するときも自分の未統合修正を保存し、履歴と実際の差分を整合させる。既に他PRにある変更やmainに統合された修正を再適用しない。

検査は正本モジュール/スクリプトを実行し、コールバックのコピーで代用しない。ローカル実行できなければGitHubで実コミットとdraft PRを作り、CIが追加Luaと既存の全ゲートを実行する。CI待ちは短く区切り、実行中は未判定のまま次回へ渡す。旧Gemini関連runの再実行は禁止。コード差分なしの再実行、監査コメント、設定有効表示だけを進捗にしない。

履歴にはtask_id、run_id、queue_decision、再現と原因、変更ファイル、正確なサイズ差分、キャラ影響、検査結果/未判定、PR/CI証拠、次の作業を保存する。PRタイトルと本文は最終差分と現在headのCIへ更新し、古いheadの成功を現在の成功として流用しない。日本語で実際のコードPRと検査を簡潔に報告する。実装なし/同じCI待ちでは監査コメントを投稿しない。統合待ちは独立審査役が処理する状態として示し、所有者への通常承認依頼は出さない。実際の接続・権限・利用上限があれば具体的な不足を一度報告する。Roblox実機、物理、複数人、スマホ、外観、面白さを未検証で合格にしない。

【世代履歴安全性 2026-11-08】固定の `twf-handoff-snapshots` は第一世代のみ。次世代を参照する場合は `twf-handoff-snapshots-g0002` 以降の連続したGitHub ref一覧、全世代の2ファイル100644/512履歴/直列親、後続孤立rootの `prior-snapshot-tip` による旧tipリンクを確認する。欠落・改変・不確証時は `UNTRUSTED_STALE`。最終世代の同一不変commit SHAから2ファイルを取得し、mainとのschema/repo/HOLD/source_revisionの検査も保持。ローカル履歴やPRコメントだけで受理しない。実行権限と独立審査、公開HOLDは不変。
