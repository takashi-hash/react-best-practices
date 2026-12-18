# 本番観測

[全体目次](../../../README.md)

## 配置するものと目的

| ファイル例 | 用途 |
| --- | --- |
| [reportWebVitals.ts](reportWebVitals.ts) | CLS・INP・LCP の名前と値をコンソールに記録 |
| `reportError.ts` | 拡張例。例外送信 |
| `reportMetric.ts` | 拡張例。性能指標送信 |

## 追加方法・配置ルール

SDKの初期化はappで行い、機密情報を除去する。

デモでは [起動処理](../../main.tsx) がセッション復元後に購読を開始する。値はブラウザの開発者ツールのデバッグレベルで確認できる。

## 関連チートシート

[observability](../../../cheatsheets/observability.md)
