# PR・CI/CD・リリース

[ライフサイクル目次](README.md) | [全体目次](../../README.md)

## 目的

変更を再現可能に検証し安全に公開する。

## 進め方・Best Practices

1. 小さな PR に仕様・変更理由・検証結果を記載する。
2. 固定 lockfile で install し品質ゲートを実行する。
3. 必要なレビューと承認を行う。
4. 環境ごとの設定・ロールバック手順を確認する。

## 成果物と配置例

- .github/workflows/ci.yml
- PR の検証結果
- ビルド成果物・リリース記録

配置は設計例であり、実装済みファイルを意味しない。

## ログイン機能を題材にした例

型検査 → Lint/依存検証 → 単体・結合 → build → E2E/VRT（依存関係に応じ並列可）→ 承認 → deploy。

## 完了条件

- [ ] 小さな PR に仕様・変更理由・検証結果を記載することを確認した。
- [ ] 固定 lockfile で install し品質ゲートを実行することを確認した。
- [ ] 必要なレビューと承認を行うことを確認した。
- [ ] 環境ごとの設定・ロールバック手順を確認することを確認した。

## Anti-patterns

- 失敗した CI を無視
- 本番秘密情報をテストに利用
- デプロイと公開を必ず同時にする

## 技術別チートシート

- [ci-cd](../ci-cd.md)
- [dependency-management](../dependency-management.md)
- [feature-flags](../feature-flags.md)
- [security](../security.md)
