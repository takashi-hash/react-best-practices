# TDD

[目次](../README.md)

**目的:** 期待する振る舞いを先にテストで定義する。

**配置先:** `対象ファイルの隣`

## Best Practices

- Red→Green→Refactor
- 純粋な業務ルールから適用
- 境界値と失敗を検証

## Anti-patterns

- 内部実装を固定するテスト
- カバレッジだけを目的化
- 失敗を確認せず実装

## 追加手順

1. 適用対象と目的を決める。
2. 上記配置先に必要なファイルを追加し、既存の責務と重複しないことを確認する。
3. 以下の例を参考に設定・実装し、失敗ケースを含めて検証する。
4. 必要な品質ゲートをCIに追加する。

## 最小例

設定・import等を省略した説明用の抜粋。実行検証は未実施。

```text
expect(canEdit('owner', 'other')).toBe(false);
```

## Checklist

- [ ] Red→Green→Refactor
- [ ] 純粋な業務ルールから適用
- [ ] 境界値と失敗を検証

## 参考資料

- https://martinfowler.com/bliki/TestDrivenDevelopment.html
- https://vitest.dev/guide/
