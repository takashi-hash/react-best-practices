# アーキテクチャ

[目次](../README.md) | 配置: `src/app, pages, features, shared`

## Best Practices / Anti-patterns

| 推奨 | 非推奨 |
| --- | --- |
| 機能単位で凝集させる | 全機能を巨大な components に集約 |
| shared は上位機能を import しない | 循環依存 |
| 業務ルールは純粋関数にする | 全処理を Hook にする |
| 機能間は公開 API を使う | 初期から不要な抽象層を作る |

**理由:** 変更範囲と依存を限定し、単体検証を容易にする。

## Code Examples

以下は要点を示す抜粋。必要な import、周辺実装、設定は省略している。

```tsx
// NG: shared から features を import
// OK: pages → features → shared
export function canEdit(ownerId: string, userId: string) {
  return ownerId === userId;
}
```

## Checklist

- [ ] 機能単位で凝集させる
- [ ] shared は上位機能を import しない
- [ ] 業務ルールは純粋関数にする
- [ ] 機能間は公開 API を使う

## References

- https://react.dev/learn/thinking-in-react

## 名簿SPAを作る順番と配置ガイド

最初の要件は「ログインした利用者が名簿を読み、編集し、保存が失敗しても入力を失わず再送信できる」です。統合HTMLと同じ9工程で進めます。工程1・2ではまだファイルを作りません。表のパスは完成時の対応先です。工程3から実装を始めます。工程5で編集できる最初のページを作り、工程6で下書きが消える操作を再現してから切り替え確認を追加します。

| 工程 | どんな時に考えるか | 設計と技術を選ぶ理由 | 完成時の対応ファイル | 確認すること |
| --- | --- | --- | --- | --- |
| 1 要件 | 保存を拒否されたら、入力はどうなる？ | 「山田 花子」を「山田 春子」に直して保存する場面を、前提・操作・結果に分ける。成功時だけを決めると、失敗時に入力を消しても気付けない。 | [tests/e2e/users/directory.spec.ts](../tests/e2e/users/directory.spec.ts) | 失敗時は一覧が「花子」、入力欄が「春子」。再送信が成功したら一覧も「春子」。 |
| 2 設計 | 検索と編集を一つの部品にまとめる？ | 編集を閉じても検索語は残したい。ページに検索語と編集対象を置き、閉じると消える下書きは子のフォームに置く。 | [src/pages/UsersPage.tsx](../src/pages/UsersPage.tsx)、[src/features/users/components/UserForm.tsx](../src/features/users/components/UserForm.tsx)、[src/features/users/index.ts](../src/features/users/index.ts) | キャンセル後、入力欄だけが消えて検索結果が残る理由を説明できる。 |
| 3 環境・契約 | 追加時にIDを送るのは誰？ | 送るのは名前とメール。IDは保存先が付ける。OpenAPIに両方の形を書き、Orvalで型と通信関数を生成すれば二重に定義せずに済む。 | [package-lock.json](../package-lock.json)、[contracts/openapi.json](../contracts/openapi.json)、[orval.config.ts](../orval.config.ts)、[src/shared/api/generated/directory.ts](../src/shared/api/generated/directory.ts) | npm ci と npm run generate が成功し、生成した addUser の引数と応答を区別できる。 |
| 4 認証 | ログインの成否を誰が覚える？ | 入力はフォームで検証し、通信の返事は認証APIで検証する。ページとルーターが同じ結果を読めるよう、Zustandに認証状態を置く。 | [src/features/auth/components/LoginForm.tsx](../src/features/auth/components/LoginForm.tsx)、[src/features/auth/api/authApi.ts](../src/features/auth/api/authApi.ts)、[src/features/auth/hooks/useSession.ts](../src/features/auth/hooks/useSession.ts)、[src/pages/LoginPage.tsx](../src/pages/LoginPage.tsx) | 認証のテスト2件が通る。未入力で送信せず、不正な応答を受け入れない。保護ページの確認は工程6。 |
| 5 名簿 | 保存したのに一覧が古いのはなぜ？ | 全件取得済みなので検索語だけをuseStateで覚え、表示行は毎回計算する。保存成功時はTanStack Queryに一覧の再取得を頼み、古い行を残さない。 | [src/pages/UsersPage.tsx](../src/pages/UsersPage.tsx)、[src/features/users/queries/usersQueries.ts](../src/features/users/queries/usersQueries.ts)、[src/features/users/queries/usersMutations.ts](../src/features/users/queries/usersMutations.ts)、[src/features/users/api/usersApi.ts](../src/features/users/api/usersApi.ts) | 名簿APIのテスト2件が通る。保存から一覧の再取得までたどれる。画面で試すのは工程6。 |
| 6 統合・復帰 | 編集中に別の人を選んだら？ | MSWと認証を準備してからルートを表示する。未保存なら今の人と次の人をuseReducerで区別し、破棄が確定するまで同じフォームを残す。 | [src/main.tsx](../src/main.tsx)、[src/app/mocks/browser.ts](../src/app/mocks/browser.ts)、[src/app/providers/AppProviders.tsx](../src/app/providers/AppProviders.tsx)、[src/app/router/AppRoutes.tsx](../src/app/router/AppRoutes.tsx)、[src/app/router/guards/RequireAuth.tsx](../src/app/router/guards/RequireAuth.tsx)、[src/features/users/editorReducer.ts](../src/features/users/editorReducer.ts) | 未認証なら /login へ移る。編集を続けると下書きが残り、破棄で相手が変わる。保存失敗後は再入力せずに再送できる。 |
| 7 品質 | 部品が動けば、操作全体も安心？ | Storybookで表示を比べ、Vitestで入力と応答の境界を調べる。画面をまたぐ操作や下書きの消失はPlaywrightでブラウザから確かめる。 | [src/features/auth/components/LoginForm.stories.tsx](../src/features/auth/components/LoginForm.stories.tsx)、[src/features/auth/components/LoginForm.test.tsx](../src/features/auth/components/LoginForm.test.tsx)、[tests/e2e/users/directory.spec.ts](../tests/e2e/users/directory.spec.ts)、[tests/e2e/users/editor-switch.spec.ts](../tests/e2e/users/editor-switch.spec.ts) | npm run check と両ビルドが成功。Vitest 4件、Playwright 4件が通る。 |
| 8 性能 | 遅いのは初回表示か、操作後か？ | 配布用ビルドを開き、web-vitalsで主な内容の表示時間（LCP）、操作から次の描画まで（INP）、予期しないずれ（CLS）を分けて観察する。 | [src/shared/observability/reportWebVitals.ts](../src/shared/observability/reportWebVitals.ts)、[src/main.tsx](../src/main.tsx) | ログインして文字を入力し、再読み込み後にConsoleで3指標の数値が読める。 |
| 9 CI | 手元で通った検査を別の環境でも再現できる？ | 依存を固定し、GitHub Actionsで契約の再生成差分と静的検査、テスト、ビルドを検証する。失敗時は最初に失敗した処理まで戻る。 | [.github/workflows/quality.yml](../.github/workflows/quality.yml)、[package.json](../package.json) | pushしたコミットとActionsの番号を照合し、SPA quality の verify が最後のE2Eまで成功する。 |

## 拡張演習：検索件数を表示する

**受け入れ条件**　ログイン後、初期名簿では「1件」、一致しない検索語では「0件」、検索語を消すと「1件」に戻る。読み込み中は件数を表示しない。

1. [UsersPage](../src/pages/UsersPage.tsx) の検索欄と一覧を開く。絞り込み済みの rows があるので、ページ内の一覧の直前に次を追加する。

   ```tsx
   {rows && <p>検索結果：{rows.length}件</p>}
   ```

2. 名簿画面を開いて上の3条件を試す。ページの表示だけを変えたので、API契約・MSW・Queryのキャッシュはそのまま利用できる。件数を別stateに持つと、入力・取得・保存のたびに同期する仕事が増える。
3. 次にユーザー選択ダイアログでも同じ検索仕様が必要になったら、両方から呼ぶ検索関数を users 内で切り出す。「結果を最大20件表示」と「履歴を20件保存」のように変更理由が異なるものは別々に管理する。
4. サーバーがページ単位で返す仕様に変わると、手元の rows.length は全件数を表せない。その段階で API の応答に総件数を定義し直し、生成・モック・取得・表示の順に更新する。

設計レビューでは「どの利用者操作を支えるか」「既存の値や関数で表せるか」「独立して変わる責務は何か」を確認する。新しい Hook、store、共有部品、domain フォルダを提案するときは、具体的な呼び出し元や業務ルールを挙げる。
