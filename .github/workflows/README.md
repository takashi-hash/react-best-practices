# CI

配置先: `.github/workflows/` ｜ [全体目次](../../README.md)

## 何を何のために置くか

以下の表は拡張時の配置例を含む。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| [quality.yml](quality.yml) | 生成差分・静的検査・単体テスト・ビルド・ブラウザ検証 |

## 依存ルール

GitHub Actions と package scripts。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. lockfile に基づく install、最小権限、失敗時 trace を設定する。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- 失敗を無視
- 認証状態を artifact に公開

## テスト

純粋関数は対象の隣の .test.ts、UI は .test.tsx。機能横断は tests/integration、重要な画面操作は tests/e2e で検証する。設定のみの場合は起動・CI で確認する。

## 関連チートシート

- [ci-cd](../../cheatsheets/ci-cd.md)

この階層の実装　[quality.yml](quality.yml)。
