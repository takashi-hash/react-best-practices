# 横断テスト

配置先: `tests/` ｜ [全体目次](../README.md)

## 何を何のために置くか

表には今後の拡張例も含む。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| `integration/` | 機能連携 |
| `e2e/` | ブラウザ操作 |
| `fixtures/` | データ |
| `mocks/` | 通信モック |

## 依存ルール

製品コードとテスト基盤。逆方向は禁止。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. 単体は対象の隣、横断シナリオはここに置く。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- 全テストを E2E にする
- テスト順序に依存

## テスト

テストの独立性と失敗時の診断を確認する。

## 下位階層

- [integration/](integration/README.md) — 結合テスト
- [e2e/](e2e/README.md) — E2E
- [fixtures/](fixtures/README.md) — テストデータ
- [mocks/](mocks/README.md) — 通信モック

## 関連チートシート

- [testing](../cheatsheets/testing.md)

## 追加の検証

- [visual/](visual/README.md): 表示差分
- [contract/](contract/README.md): API契約

## テスト種別の選択

単体は純粋関数、コンポーネントは利用者の操作、結合は複数部品や通信境界、E2E は重要なブラウザ操作、visual は表示差分、contract は提供側と利用側の契約を検証する。MSW はモック基盤であり実 API の認可や契約適合を保証しない。実バックエンドを使う検証とモック検証を区別する。
