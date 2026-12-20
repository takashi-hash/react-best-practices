# React Best Practices


[React 総合実習帳をダウンロード](https://github.com/takashi-hash/react-best-practices/raw/refs/heads/main/docs/react-workbook.html)。最初に名簿SPAの9工程を表示します。要件を選ぶと、設計の理由・完成時のファイル・確認方法から本編へ進めます。講座検索や予約変更は、条件を変えて考える比較演習です。本編56ページ（41テーマを含む）と個別演習22ページを1ファイルで読めます。

[アーキテクチャMDから学ぶ：9工程の配置ガイドと拡張演習](cheatsheets/architecture.md#名簿spaを作る順番と配置ガイド)

[実習帳一覧・おすすめの読み順](docs/README.md#実習帳一覧)

[純粋関数と定数の置き場](cheatsheets/functions-and-constants.md)では、名簿検索を例に、画面内・機能内・共通のどこに処理を置くかを説明します。

## 動かして学ぶユーザー管理SPA

Node.js 26.8.1 で `npm ci`、`npm run dev` の順に実行し、表示されたURLを開く。デモアカウントは `demo@example.com` / `demo1234`。ログイン後に名前・メールで検索し、ユーザーを追加・編集できる。書きかけのまま別の人を選ぶと「編集を続ける」「破棄して切り替える」を選べる。

[最小SPAの提案・階層・検証記録](docs/minimal-spa.md) に実装ファイルと再現手順をまとめた。構成図には実装ファイルを掲載し、拡張例を別表に分けた。

## 本編と実装の対応

| 工程 | 判断すること | 完成時の主なファイル |
| --- | --- | --- |
| 1 要件 | 保存を拒否されたら、入力はどうなる？ | [tests/e2e/users/directory.spec.ts](tests/e2e/users/directory.spec.ts) |
| 2 設計 | 検索と編集を一つの部品にまとめる？ | [src/pages/UsersPage.tsx](src/pages/UsersPage.tsx)、[src/features/users/components/UserForm.tsx](src/features/users/components/UserForm.tsx)、[src/features/users/index.ts](src/features/users/index.ts) |
| 3 環境・契約 | 追加時にIDを送るのは誰？ | [package-lock.json](package-lock.json)、[contracts/openapi.json](contracts/openapi.json)、[orval.config.ts](orval.config.ts)、[src/shared/api/generated/directory.ts](src/shared/api/generated/directory.ts) |
| 4 認証 | ログインの成否を誰が覚える？ | [src/features/auth/components/LoginForm.tsx](src/features/auth/components/LoginForm.tsx)、[src/features/auth/api/authApi.ts](src/features/auth/api/authApi.ts)、[src/features/auth/hooks/useSession.ts](src/features/auth/hooks/useSession.ts)、[src/pages/LoginPage.tsx](src/pages/LoginPage.tsx) |
| 5 名簿 | 保存したのに一覧が古いのはなぜ？ | [src/pages/UsersPage.tsx](src/pages/UsersPage.tsx)、[src/features/users/queries/usersQueries.ts](src/features/users/queries/usersQueries.ts)、[src/features/users/queries/usersMutations.ts](src/features/users/queries/usersMutations.ts)、[src/features/users/api/usersApi.ts](src/features/users/api/usersApi.ts) |
| 6 統合・復帰 | 編集中に別の人を選んだら？ | [src/main.tsx](src/main.tsx)、[src/app/mocks/browser.ts](src/app/mocks/browser.ts)、[src/app/providers/AppProviders.tsx](src/app/providers/AppProviders.tsx)、[src/app/router/AppRoutes.tsx](src/app/router/AppRoutes.tsx)、[src/app/router/guards/RequireAuth.tsx](src/app/router/guards/RequireAuth.tsx)、[src/features/users/editorReducer.ts](src/features/users/editorReducer.ts) |
| 7 品質 | 部品が動けば、操作全体も安心？ | [src/features/auth/components/LoginForm.stories.tsx](src/features/auth/components/LoginForm.stories.tsx)、[src/features/auth/components/LoginForm.test.tsx](src/features/auth/components/LoginForm.test.tsx)、[tests/e2e/users/directory.spec.ts](tests/e2e/users/directory.spec.ts)、[tests/e2e/users/editor-switch.spec.ts](tests/e2e/users/editor-switch.spec.ts) |
| 8 性能 | 遅いのは初回表示か、操作後か？ | [src/shared/observability/reportWebVitals.ts](src/shared/observability/reportWebVitals.ts)、[src/main.tsx](src/main.tsx) |
| 9 CI | 手元で通った検査を別の環境でも再現できる？ | [.github/workflows/quality.yml](.github/workflows/quality.yml)、[package.json](package.json) |

工程1・2は要件と設計の検討です。工程3でファイル作成を開始し、工程6で起動して下書きの切り替え確認を追加します。

## 開発ライフサイクル

[工程別チートシート（仕様 → 設計 → API/UI → 統合 → 品質 → リリース → 監視）](cheatsheets/development-lifecycle/README.md)

React + TypeScript SPA の設計・実装・テスト早見表。

## チートシート

[技術別チートシートの目次](cheatsheets/README.md)

| 技術 | ファイル |
| --- | --- |
| アーキテクチャ | [architecture.md](cheatsheets/architecture.md) |
| TypeScript | [typescript.md](cheatsheets/typescript.md) |
| レンダリング | [rendering.md](cheatsheets/rendering.md) |
| Hooks / Custom Hooks | [hooks.md](cheatsheets/hooks.md) |
| メモ化 / React Compiler | [memoization.md](cheatsheets/memoization.md) |
| 状態管理（useState・useReducer） | [state-management.md](cheatsheets/state-management.md) |
| TanStack Query | [tanstack-query.md](cheatsheets/tanstack-query.md) |
| React Hook Form | [react-hook-form.md](cheatsheets/react-hook-form.md) |
| Zod | [zod.md](cheatsheets/zod.md) |
| React Router | [react-router.md](cheatsheets/react-router.md) |
| ログイン・ページ保護 | [authentication.md](cheatsheets/authentication.md) |
| セキュリティ | [security.md](cheatsheets/security.md) |
| レスポンシブ・折り返し | [responsive-layout.md](cheatsheets/responsive-layout.md) |
| アクセシビリティ | [accessibility.md](cheatsheets/accessibility.md) |
| 性能 | [performance.md](cheatsheets/performance.md) |
| 単体・結合テスト | [testing.md](cheatsheets/testing.md) |
| Playwright E2E | [playwright.md](cheatsheets/playwright.md) |
| エラーハンドリング | [error-handling.md](cheatsheets/error-handling.md) |
| CI/CD・品質 | [ci-cd.md](cheatsheets/ci-cd.md) |

## 開発手法・品質管理チートシート

| 手法 | ファイル |
| --- | --- |
| コンポーネント駆動開発 | [component-driven-development.md](cheatsheets/component-driven-development.md) |
| Storybook | [storybook.md](cheatsheets/storybook.md) |
| コロケーション | [colocation.md](cheatsheets/colocation.md) |
| コンポーネント設計パターン | [component-design-patterns.md](cheatsheets/component-design-patterns.md) |
| デザインシステム | [design-system.md](cheatsheets/design-system.md) |
| デザイントークン | [design-tokens.md](cheatsheets/design-tokens.md) |
| API契約駆動開発 | [api-contract-first.md](cheatsheets/api-contract-first.md) |
| APIコード生成 | [api-code-generation.md](cheatsheets/api-code-generation.md) |
| モック駆動開発 | [mock-driven-development.md](cheatsheets/mock-driven-development.md) |
| アーキテクチャ自動検証 | [architecture-enforcement.md](cheatsheets/architecture-enforcement.md) |
| 依存注入 | [dependency-injection.md](cheatsheets/dependency-injection.md) |
| デッドコード検出 | [dead-code-detection.md](cheatsheets/dead-code-detection.md) |
| TDD | [test-driven-development.md](cheatsheets/test-driven-development.md) |
| BDD | [behavior-driven-development.md](cheatsheets/behavior-driven-development.md) |
| ビジュアルリグレッション | [visual-regression-testing.md](cheatsheets/visual-regression-testing.md) |
| 契約テスト | [contract-testing.md](cheatsheets/contract-testing.md) |
| ADR | [architecture-decision-records.md](cheatsheets/architecture-decision-records.md) |
| オブザーバビリティ | [observability.md](cheatsheets/observability.md) |
| Feature Flags | [feature-flags.md](cheatsheets/feature-flags.md) |
| 依存管理 | [dependency-management.md](cheatsheets/dependency-management.md) |

## ディレクトリ別配置ガイド

| 階層 | 責務 |
| --- | --- |
| [src/](src/README.md) | アプリ本体 |
| [src/app/](src/app/README.md) | アプリ基盤 |
| [src/layouts/](src/layouts/README.md) | レイアウト |
| [src/pages/](src/pages/README.md) | ページ |
| [src/features/](src/features/README.md) | 機能単位 |
| [src/shared/](src/shared/README.md) | 共通基盤 |
| [src/test/](src/test/README.md) | テスト共通設定 |
| [tests/](tests/README.md) | 横断テスト |
| [.github/workflows/](.github/workflows/README.md) | CI |

## 開発ツール・観測・検証の配置ガイド

| 階層 | 責務 |
| --- | --- |
| [.storybook/](.storybook/README.md) | Storybook設定 |
| [contracts/](contracts/README.md) | API契約 |
| [src/shared/api/generated/](src/shared/api/generated/README.md) | 生成APIコード |
| [src/shared/observability/](src/shared/observability/README.md) | Web Vitalsのコンソール計測 |
| [src/shared/styles/tokens/](src/shared/styles/tokens/README.md) | デザイントークン |
| [tests/visual/](tests/visual/README.md) | 専用階層の拡張例。現行の画像比較はユーザー管理E2Eに同居 |
| [tests/contract/](tests/contract/README.md) | 契約テスト |
| [docs/](docs/README.md) | 設計記録 |
| [docs/adr/](docs/adr/README.md) | ADR |

## 開発フロー

受け入れ条件 → API契約（必要時） → 型・モック生成 → UI独立開発 → 機能統合 → 型・依存・テスト検証 → CI → 本番観測。全ツールを必須とはしない。

## 名簿SPAの実装ファイル

実習で完成する46ファイル。説明用のREADME、教材と教材生成スクリプトはこの図から除いています。

```text
react-best-practices/
├── .dependency-cruiser.cjs
├── .github/
│   └── workflows/
│       └── quality.yml
├── .gitignore
├── .storybook/
│   ├── main.ts
│   └── preview.ts
├── contracts/
│   └── openapi.json
├── eslint.config.js
├── index.html
├── knip.json
├── orval.config.ts
├── package-lock.json
├── package.json
├── playwright.config.ts
├── public/
│   └── mockServiceWorker.js
├── src/
│   ├── app/
│   │   ├── mocks/
│   │   │   └── browser.ts
│   │   ├── providers/
│   │   │   └── AppProviders.tsx
│   │   └── router/
│   │       ├── AppRoutes.tsx
│   │       └── guards/
│   │           └── RequireAuth.tsx
│   ├── features/
│   │   ├── auth/
│   │   │   ├── api/
│   │   │   │   ├── authApi.test.ts
│   │   │   │   └── authApi.ts
│   │   │   ├── components/
│   │   │   │   ├── LoginForm.stories.tsx
│   │   │   │   ├── LoginForm.test.tsx
│   │   │   │   └── LoginForm.tsx
│   │   │   ├── hooks/
│   │   │   │   └── useSession.ts
│   │   │   ├── index.ts
│   │   │   └── schemas/
│   │   │       └── sessionSchema.ts
│   │   └── users/
│   │       ├── api/
│   │       │   ├── usersApi.test.ts
│   │       │   └── usersApi.ts
│   │       ├── components/
│   │       │   └── UserForm.tsx
│   │       ├── editorReducer.ts
│   │       ├── index.ts
│   │       ├── queries/
│   │       │   ├── usersMutations.ts
│   │       │   └── usersQueries.ts
│   │       └── schemas/
│   │           └── userSchema.ts
│   ├── layouts/
│   │   └── AppLayout.tsx
│   ├── main.tsx
│   ├── pages/
│   │   ├── LoginPage.tsx
│   │   └── UsersPage.tsx
│   └── shared/
│       ├── api/
│       │   └── generated/
│       │       └── directory.ts
│       ├── observability/
│       │   └── reportWebVitals.ts
│       └── styles/
│           └── app.css
├── tests/
│   └── e2e/
│       └── users/
│           ├── directory.spec.ts
│           ├── directory.spec.ts-snapshots/
│           │   └── login-darwin.png
│           └── editor-switch.spec.ts
├── tsconfig.json
└── vite.config.ts
```

### 拡張例を使うタイミング

| 追加の要件 | 現在の実装 | 必要になった場合の置き場 |
| --- | --- | --- |
| ルートが増えて機能単位で管理したい | [AppRoutes.tsx](src/app/router/AppRoutes.tsx) | [router/routes](src/app/router/routes/README.md) |
| 認証に紐づく別のサーバーデータをキャッシュしたい | [useSession.ts](src/features/auth/hooks/useSession.ts) | [auth/queries](src/features/auth/queries/README.md) |
| 複数画面で名簿の業務ルールを共有したい | [editorReducer.ts](src/features/users/editorReducer.ts) は編集画面の切替規則 | [users/domain](src/features/users/domain/README.md) |
| 複数機能でボタンや色を統一したい | [app.css](src/shared/styles/app.css) | [共有UI](src/shared/components/ui/README.md)・[トークン](src/shared/styles/tokens/README.md) |
| 画像比較に専用の実行環境が必要 | [directory.spec.ts](tests/e2e/users/directory.spec.ts) | [tests/visual](tests/visual/README.md) |

各チートシートは推奨・非推奨・理由・コード抜粋・チェックリスト・公式資料で構成する。コード抜粋は実行検証未実施。チートシート内の例にはバージョン指定がないため導入時に互換性とリリース情報を確認する。

## ライセンス

本プロジェクトで作成したコード、教材本文、図版、演習サンプルは [MIT License](LICENSE.md) で提供します。第三者の著作物には各権利者のライセンスが適用されます。同梱の Mock Service Worker の著作権表示と許諾文は [MSW-LICENSE.md](public/MSW-LICENSE.md) に記載しています。

## サーバー認証の演習

[Better Authで名簿APIを保護する](docs/examples/better-auth-server/README.md)
