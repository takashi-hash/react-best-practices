# 共通スタイル

配置先: `src/shared/styles/` ｜ [全体目次](../../../README.md)

## 何を何のために置くか

以下の表は拡張時の配置例を含む。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| `tokens.css` | 色・余白 |
| [app.css](app.css) | 基礎スタイル |

## 依存ルール

機能に依存しない。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. デザイントークンと基礎スタイルを定義し、機能固有 CSS は利用箇所の近くへ。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- 全要素に固定幅
- overflow:hidden で問題を隠す

## テスト

純粋関数は対象の隣の .test.ts、UI は .test.tsx。機能横断は tests/integration、重要な画面操作は tests/e2e で検証する。設定のみの場合は起動・CI で確認する。

## 関連チートシート

- [responsive-layout](../../../cheatsheets/responsive-layout.md)

## デザイントークン

- [tokens/](tokens/README.md): 共通の設計値。

この階層の実装　[app.css](app.css)。
