# アプリ本体

配置先: `src/` ｜ [全体目次](../README.md)

[実装順と配置先の対応表](../cheatsheets/architecture.md#名簿spaを作る順番と配置ガイド)

## 何を何のために置くか

以下の表は拡張時の配置例を含む。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| `main.tsx` | 起動と依存の組み立て |
| `pages/UsersPage.tsx` | 画面の組み立て |
| `features/users/` | 機能の実装 |
| `shared/` | 汎用部品 |

## 依存ルール

app → pages/layouts → features → shared。下位から上位への import は禁止。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. 新しい機能は features に置き、ページから公開 API を利用する。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- 全処理を App.tsx に置く
- shared から features を参照

## テスト

純粋関数は対象の隣の .test.ts、UI は .test.tsx。機能横断は tests/integration、重要な画面操作は tests/e2e で検証する。設定のみの場合は起動・CI で確認する。

## 下位階層

- [app/](app/README.md) — アプリ基盤
- [layouts/](layouts/README.md) — レイアウト
- [pages/](pages/README.md) — ページ
- [features/](features/README.md) — 機能単位
- [shared/](shared/README.md) — 共通基盤
- [test/](test/README.md) — テスト共通設定

## 関連チートシート

- [architecture](../cheatsheets/architecture.md)

## 階層の選び方

app は組み立て、pages はルート単位の画面、layouts は複数画面の枠、features は業務機能、shared は機能非依存の部品。矢印は import の許可方向であり、すべての層を経由する義務ではない。pages/layouts は shared に直接依存してよい。test は製品の依存階層ではない。Vite の入口は通常 src/main.tsx だが、index.html の参照を合わせれば main.tsx でもよい。

この階層の実装　[main.tsx](main.tsx)。
