# 依存管理

[目次](../README.md)

**目的:** 再現性・互換性・供給網の安全性を維持する。

**配置先:** `package.json, lockfile, CI`

## Best Practices

- lockfileをコミット
- CIで固定install
- 更新PRをテスト
- 不要依存を削除

## Anti-patterns

- CIで毎回最新版を取得
- 監査結果を無条件force修正
- 同種ライブラリを重複導入

## 追加手順

1. 適用対象と目的を決める。
2. 上記配置先に必要なファイルを追加し、既存の責務と重複しないことを確認する。
3. 以下の例を参考に設定・実装し、失敗ケースを含めて検証する。
4. 必要な品質ゲートをCIに追加する。

## 最小例

設定・import等を省略した説明用の抜粋。実行検証は未実施。

```bash
npm ci
npm audit
npm outdated
```

## Checklist

- [ ] lockfileをコミット
- [ ] CIで固定install
- [ ] 更新PRをテスト
- [ ] 不要依存を削除

## 参考資料

- https://docs.npmjs.com/cli/commands/npm-ci
- https://docs.github.com/en/code-security/dependabot
