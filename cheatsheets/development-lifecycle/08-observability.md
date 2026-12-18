# 本番監視・継続改善

[ライフサイクル目次](README.md) | [全体目次](../../README.md)

## 目的

実利用の障害・性能を把握し次の改善につなげる。

## 進め方・Best Practices

1. エラー・release・Web Vitals を観測する。
2. 個人情報を除去しサンプリングを設定する。
3. 障害を再現し回帰テストを追加する。
4. 優先順位を更新し仕様・設計へ戻す。

## 成果物と配置例

- src/shared/observability/
- 監視設定・障害 Issue
- 回帰テスト

配置は設計例であり、実装済みファイルを意味しない。

## ログイン機能を題材にした例

ログイン失敗率や INP の悪化を調査し、再現テストと修正を次の PR に含める。

## 完了条件

- [ ] エラー・release・Web Vitals を観測することを確認した。
- [ ] 個人情報を除去しサンプリングを設定することを確認した。
- [ ] 障害を再現し回帰テストを追加することを確認した。
- [ ] 優先順位を更新し仕様・設計へ戻すことを確認した。

## Anti-patterns

- トークンをログ送信
- 開発環境の性能だけで判断
- 期限切れフラグを放置

## 技術別チートシート

- [observability](../observability.md)
- [performance](../performance.md)
- [feature-flags](../feature-flags.md)
- [dependency-management](../dependency-management.md)
