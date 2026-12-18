# レイアウト

配置先: `src/layouts/` ｜ [全体目次](../../README.md)

## 何を何のために置くか

以下の表は拡張時の配置例を含む。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| `AppLayout.tsx` | ヘッダーと Outlet |
| `PublicLayout.tsx` | 公開画面の枠 |

## 依存ルール

shared UI と必要な feature 公開 API。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. 共通の画面枠を定義し、子画面は Outlet で表示する。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- ページ固有のフォームを共通枠に置く
- 固定幅で横にはみ出す

## テスト

純粋関数は対象の隣の .test.ts、UI は .test.tsx。機能横断は tests/integration、重要な画面操作は tests/e2e で検証する。設定のみの場合は起動・CI で確認する。

## 関連チートシート

- [responsive-layout](../../cheatsheets/responsive-layout.md)

## pages・components との違い

Layout は複数ルートで維持するヘッダー、ナビゲーション、画面枠。Page はルート固有の内容、Button などは shared、LoginForm は auth に置く。Outlet はネストルートの枠に使うもので、すべてのレイアウト部品に必須ではない。狭幅、長文、キーボード操作を検証する。

この階層の実装　[AppLayout.tsx](AppLayout.tsx)。
