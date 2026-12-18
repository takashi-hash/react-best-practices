# API契約駆動開発

[目次](../README.md)

**目的:** APIの入出力とエラー契約を実装前に合意する。

**配置先:** `contracts/`

## Best Practices

- OpenAPIを原本にする
- 認証・エラー・ページングを明記
- 破壊的変更をレビュー
- 生成型と実行時検証を区別

## Anti-patterns

- 口頭仕様だけ
- フロント独自の型を手書きで同期
- 生成型だけで外部JSONを信用

## 追加手順

1. 適用対象と目的を決める。
2. 上記配置先に必要なファイルを追加し、既存の責務と重複しないことを確認する。
3. 以下の例を参考に設定・実装し、失敗ケースを含めて検証する。
4. 必要な品質ゲートをCIに追加する。

## 最小例

設定・import等を省略した説明用の抜粋。実行検証は未実施。

```yaml
paths:
  /users:
    get:
      operationId: listUsers
      responses:
        '200':
          description: User list
```

## Checklist

- [ ] OpenAPIを原本にする
- [ ] 認証・エラー・ページングを明記
- [ ] 破壊的変更をレビュー
- [ ] 生成型と実行時検証を区別

## 参考資料

- https://spec.openapis.org/oas/latest.html
