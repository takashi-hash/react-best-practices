# 共通基盤

配置先: `src/shared/` ｜ [全体目次](../../README.md)

## 何を何のために置くか

表には今後の拡張例も含む。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| `components/` | 汎用 UI |
| [api/](api/README.md) | 通信基盤 |
| [observability/](observability/README.md) | Web Vitalsの計測 |
| `hooks/` | 汎用 Hook |
| `utils/` | 純粋関数 |

## 依存ルール

外部ライブラリと shared 内の下位部品のみ。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. 機能に依存しない契約が成立する場合に共通化する。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- 機能固有の型や業務ルールを移す
- 巨大な万能 utils

## テスト

純粋関数は対象の隣の .test.ts、UI は .test.tsx。機能横断は tests/integration、重要な画面操作は tests/e2e で検証する。設定のみの場合は起動・CI で確認する。

## 下位階層

- [components/](components/README.md) — 共通コンポーネント
- [hooks/](hooks/README.md) — 汎用 Hook
- [api/](api/README.md) — HTTP 基盤
- [stores/](stores/README.md) — 共有クライアント状態
- [schemas/](schemas/README.md) — 共通スキーマ
- [types/](types/README.md) — 共通型
- [utils/](utils/README.md) — 純粋関数
- [constants/](constants/README.md) — 共通定数
- [styles/](styles/README.md) — 共通スタイル

## 関連チートシート

- [architecture](../../cheatsheets/architecture.md)

## 本番観測

- [observability/](observability/README.md): エラー・性能計測の共通処理。

## 共通化の判断

複数機能で利用でき、業務用語や特定 endpoint に依存しない契約を持つ部品を置く。見た目が似ているだけで共通化しない。外部ライブラリへの依存は許可するが shared 内でも循環は禁止。stores は共有クライアント状態、schemas は共通の実行時契約、types は静的契約、constants は共通定数、styles は基礎スタイル、observability は観測処理を担当する。
