# Feature Flags

[目次](../README.md)

**目的:** デプロイと機能公開を分離する。

**配置先:** `src/app/config, 必要に応じshared`

## Best Practices

- 既定値と障害時挙動を定義
- 所有者と削除期限を設定
- 両分岐をテスト
- 認可はサーバーで強制

## Anti-patterns

- フラグを権限チェックに使う
- 期限切れフラグを放置
- 全コンポーネントにSDKを直接埋め込む

## 追加手順

1. 適用対象と目的を決める。
2. 上記配置先に必要なファイルを追加し、既存の責務と重複しないことを確認する。
3. 以下の例を参考に設定・実装し、失敗ケースを含めて検証する。
4. 必要な品質ゲートをCIに追加する。

## 最小例

設定・import等を省略した説明用の抜粋。実行検証は未実施。

```tsx
return enabled ? <NewUsersPage /> : <UsersPage />;
```

## Checklist

- [ ] 既定値と障害時挙動を定義
- [ ] 所有者と削除期限を設定
- [ ] 両分岐をテスト
- [ ] 認可はサーバーで強制

## 参考資料

- https://openfeature.dev/docs/reference/intro/
