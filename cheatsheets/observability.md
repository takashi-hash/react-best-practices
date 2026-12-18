# オブザーバビリティ

[目次](../README.md)

**目的:** 本番の障害と性能を観測する。

**配置先:** `src/shared/observability`

## Best Practices

- LCP・INP・CLSを計測
- 例外とreleaseを関連付け
- 個人情報を除去
- サンプリングを設計

## Anti-patterns

- トークンや入力値をログ送信
- 開発環境の計測だけで判断
- 全イベントを無制限送信

## 追加手順

1. 適用対象と目的を決める。
2. 上記配置先に必要なファイルを追加し、既存の責務と重複しないことを確認する。
3. 以下の例を参考に設定・実装し、失敗ケースを含めて検証する。
4. 必要な品質ゲートをCIに追加する。

## 最小例

設定・import等を省略した説明用の抜粋。実行検証は未実施。

```text
onLCP(reportMetric);
onINP(reportMetric);
onCLS(reportMetric);
```

## Checklist

- [ ] LCP・INP・CLSを計測
- [ ] 例外とreleaseを関連付け
- [ ] 個人情報を除去
- [ ] サンプリングを設計

## 参考資料

- https://web.dev/articles/vitals
- https://docs.sentry.io/platforms/javascript/guides/react/
