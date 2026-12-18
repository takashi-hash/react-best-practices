# 契約テスト

[目次](../README.md)

**目的:** API提供側と利用側の互換性を検証する。

**配置先:** `tests/contract, contracts`

## Best Practices

- OpenAPI適合性とconsumer-driven contractを区別
- 提供側で検証
- 破壊的変更をCIで検出

## Anti-patterns

- モック成功を契約適合の証拠にする
- 実APIの認可検証を省略
- 全応答を固定snapshot化

## 追加手順

1. 適用対象と目的を決める。
2. 上記配置先に必要なファイルを追加し、既存の責務と重複しないことを確認する。
3. 以下の例を参考に設定・実装し、失敗ケースを含めて検証する。
4. 必要な品質ゲートをCIに追加する。

## 最小例

設定・import等を省略した説明用の抜粋。実行検証は未実施。

```text
consumer expectation → provider verification → CI gate
```

## Checklist

- [ ] OpenAPI適合性とconsumer-driven contractを区別
- [ ] 提供側で検証
- [ ] 破壊的変更をCIで検出

## 参考資料

- https://docs.pact.io/
