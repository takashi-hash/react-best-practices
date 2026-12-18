# APIコード生成

[目次](../README.md)

**目的:** 契約から型・通信・必要に応じQueryやモックを生成する。

**配置先:** `contracts/, src/shared/api/generated, orval.config.ts`

## Best Practices

- 生成器の版を固定
- 生成物は手編集しない
- 共通HTTP設定をmutator等で注入
- CIで再生成差分を検査

## Anti-patterns

- 生成物を直接修正
- 生成型と手書き型を重複
- 生成コードを全画面から無制限に参照

## 追加手順

1. 適用対象と目的を決める。
2. 上記配置先に必要なファイルを追加し、既存の責務と重複しないことを確認する。
3. 以下の例を参考に設定・実装し、失敗ケースを含めて検証する。
4. 必要な品質ゲートをCIに追加する。

## 最小例

設定・import等を省略した説明用の抜粋。実行検証は未実施。

```text
OpenAPI → Orval → generated client → feature API / query → UI
```

## Checklist

- [ ] 生成器の版を固定
- [ ] 生成物は手編集しない
- [ ] 共通HTTP設定をmutator等で注入
- [ ] CIで再生成差分を検査

## 参考資料

- https://orval.dev/overview
- https://openapi-ts.dev/
