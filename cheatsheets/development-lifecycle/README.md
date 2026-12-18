# React SPA 開発ライフサイクル

[全体目次](../../README.md) | [技術別目次](../README.md)

## 名簿SPAの9工程との対応

[本編と共通の9工程](../architecture.md#名簿spaを作る順番と配置ガイド)のうち、工程1・2で仕様と設計、3で契約、4・5でUIと通信、6で統合、7で品質、8でローカルの性能計測、9でCIを扱います。下の01〜08は汎用の開発サイクルの分類です。本番公開・本番監視は名簿SPAの拡張例です。

## 階層と関係

開発工程は「いつ・何をするか」、開発手法は「どう進めるか」、ツールは「何で実現するか」、成果物は「何をどこに残すか」を表す。以下は反復型の推奨フローであり、ウォーターフォールや全ツール導入を強制しない。

```mermaid
flowchart TD
  A["01 仕様・受け入れ条件"] --> B["02 設計"]
  B --> C["03 API契約・モック"]
  B --> D["04 UI独立開発"]
  C --> E["05 機能統合"]
  D --> E
  E --> F["06 品質検証"]
  F --> G["07 PR・CI/CD"]
  G --> H["08 本番監視"]
  H --> A
  F -->|修正| E
```

APIが不要な機能は03を省略できる。03と04は契約合意後に並行可能。テスト・静的解析は実装中から実行し、06で初めて行うものではない。

## 工程別チートシート

| 工程 | 目的 | 主な手法・技術 | 成果物 |
| --- | --- | --- | --- |
| [01 仕様](01-requirements.md) | 期待結果を定義 | BDD・受け入れ条件 | 仕様・Issue |
| [02 設計](02-design.md) | 責務・依存を決定 | Feature-based・ADR・DI | 配置案・ADR |
| [03 API](03-api-contract.md) | 契約を合意 | OpenAPI・Orval・MSW | 契約・生成物・モック |
| [04 UI](04-ui-development.md) | 独立したUI開発 | CDD・Storybook・Tokens | UI・Story |
| [05 統合](05-integration.md) | 機能を接続 | Router・Query・RHF・Zod | Feature・Page |
| [06 品質](06-quality.md) | 退行を検出 | Vitest・Playwright・VRT・axe | テスト・結果 |
| [07 リリース](07-release.md) | 安全に公開 | GitHub Actions・Flags | ビルド・リリース |
| [08 監視](08-observability.md) | 本番から学ぶ | Sentry・Web Vitals | 指標・障害・改善Issue |

## 横断的な活動

| 活動 | 適用時期 | 手段 |
| --- | --- | --- |
| TDD | 設計・実装中 | Vitest、Red/Green/Refactor |
| コロケーション | ファイル追加時 | 実装・テスト・Storyを隣接 |
| 依存制約 | 設計からCIまで | ESLint、dependency-cruiser |
| 未使用コード検出 | 実装・CI | Knip |
| セキュリティ | 仕様から運用まで | サーバー認可、XSS/CSRF対策、依存監査 |
| アクセシビリティ | UI設計から検証まで | axe、キーボード・支援技術の手動確認 |
| 性能 | 設計・実装・本番 | Profiler、Web Vitals |
| 依存管理 | 全工程 | lockfile、更新PR、CI |

## 品質検証の階層（何を保証するか）

| 分類 | 検証対象 | 技術 |
| --- | --- | --- |
| 静的 | 型・React規則・依存・未使用コード | TypeScript、ESLint、dependency-cruiser、Knip |
| 振る舞い | 純粋関数・UI・通信境界 | Vitest、Testing Library、MSW |
| 契約 | API提供側と利用側の互換性 | OpenAPI検証、Pact等 |
| ブラウザ | 重要なユーザー操作 | Playwright |
| 表示 | 意図しない画像差分 | Playwright、Chromatic |
| アクセシビリティ | 自動検出可能な問題と手動操作 | axe-core、手動検証 |
| 本番 | 実利用の性能・障害 | Web Vitals、Sentry等 |

## 導入優先度の目安

基本: TypeScript、ESLint、単体/結合テスト、重要なE2E、CI、認可・アクセシビリティ。UIが多い場合: Storybook、CDD、VRT、デザインシステム。外部APIがある場合: OpenAPI、生成、MSW、契約テスト。規模・運用要件に応じて: ADR、Knip、依存制約、監視、Feature Flags、モノレポ（Nx/Turborepo）。優先度は採用率ではなくプロジェクトの必要性による判断。

## 公式資料

- [React](https://react.dev/learn)
- [Storybook](https://storybook.js.org/docs)
- [OpenAPI](https://spec.openapis.org/oas/latest.html)
- [Orval](https://orval.dev/)
- [MSW](https://mswjs.io/docs/)
- [Playwright](https://playwright.dev/docs/best-practices)
- [GitHub Actions](https://docs.github.com/en/actions)
- [Web Vitals](https://web.dev/articles/vitals)
