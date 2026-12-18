# アーキテクチャ・設計

[ライフサイクル目次](README.md) | [全体目次](../../README.md)

## 目的

変更範囲と依存境界を決める。

## 進め方・Best Practices

1. 既存機能か新規 feature か判断する。
2. 状態の所有者と API 境界を決める。
3. 重要な選択を ADR に記録する。
4. 依存制約とテスト方針を決める。

## 成果物と配置例

- src/features/ の配置案
- docs/adr/ の判断記録
- 依存検証設定（必要時）

配置は設計例であり、実装済みファイルを意味しない。

## ログイン機能を題材にした例

auth はセッション、users はユーザー管理。ページが両者を組み合わせる。shared は機能に依存しない。

## 完了条件

- [ ] 既存機能か新規 feature か判断することを確認した。
- [ ] 状態の所有者と API 境界を決めることを確認した。
- [ ] 重要な選択を ADR に記録することを確認した。
- [ ] 依存制約とテスト方針を決めることを確認した。

## Anti-patterns

- 全機能を shared に集約
- 全階層を形式的に作成
- 依存ルールを文章だけにする

## 技術別チートシート

- [architecture](../architecture.md)
- [architecture-enforcement](../architecture-enforcement.md)
- [architecture-decision-records](../architecture-decision-records.md)
- [dependency-injection](../dependency-injection.md)
- [state-management](../state-management.md)
- [colocation](../colocation.md)
