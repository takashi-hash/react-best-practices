# デッドコード検出

[目次](../README.md)

**目的:** 未使用ファイル・export・依存を検出する。

**配置先:** `knip.json, CI`

## Best Practices

- entryとframework pluginを設定
- 動的参照を確認
- 削除前に利用箇所とテストを確認

## Anti-patterns

- 検出結果を無条件削除
- 未使用依存を放置
- 全警告をignore

## 追加手順

1. 適用対象と目的を決める。
2. 上記配置先に必要なファイルを追加し、既存の責務と重複しないことを確認する。
3. 以下の例を参考に設定・実装し、失敗ケースを含めて検証する。
4. 必要な品質ゲートをCIに追加する。

## 最小例

設定・import等を省略した説明用の抜粋。実行検証は未実施。

```bash
npx knip
```

## Checklist

- [ ] entryとframework pluginを設定
- [ ] 動的参照を確認
- [ ] 削除前に利用箇所とテストを確認

## 参考資料

- https://knip.dev/
