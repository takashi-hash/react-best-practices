# 依存注入

[目次](../README.md)

**目的:** 外部依存を差し替え可能にする。

**配置先:** `src/app/providers, features/*/api`

## Best Practices

- 関数引数で依存を受け取る
- 組み立てはappで行う
- ContextはReactで共有が必要な場合に使う

## Anti-patterns

- 全関数にDIコンテナを導入
- グローバルsingletonへ暗黙依存
- テストのためだけに過剰抽象化

## 追加手順

1. 適用対象と目的を決める。
2. 上記配置先に必要なファイルを追加し、既存の責務と重複しないことを確認する。
3. 以下の例を参考に設定・実装し、失敗ケースを含めて検証する。
4. 必要な品質ゲートをCIに追加する。

## 最小例

設定・import等を省略した説明用の抜粋。実行検証は未実施。

```text
function createUsersApi(http: HttpClient) {
  return { list: () => http.get('/users') };
}
```

## Checklist

- [ ] 関数引数で依存を受け取る
- [ ] 組み立てはappで行う
- [ ] ContextはReactで共有が必要な場合に使う

## 参考資料

- https://react.dev/reference/react/useContext
