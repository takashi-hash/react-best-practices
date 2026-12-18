# 機能単位（Feature-based Architecture）

[全体目次](../../README.md)

業務上の目的ごとに UI・通信・状態・ルールをまとめる階層。技術別の巨大なフォルダに分散させないことで、一つの機能変更の影響範囲を限定する。

## 機能の分類

| フォルダ | 責務 | 分離理由 |
| --- | --- | --- |
| [auth/](auth/README.md) | 本人確認、ログイン、ログアウト、セッション | 認証状態のライフサイクルを管理する |
| [users/](users/README.md) | ユーザー一覧・詳細・編集・削除 | ユーザーという業務データを管理する |

auth と users は同じ人物を扱っても変更理由が異なる。users は機能分割の例であり必須ではない。ECなら products、orders、cart などを必要に応じて追加する。権限管理が複雑なら permissions を独立させてもよい。

## 機能内の配置

| 階層 | 何を置くか | なぜ分けるか |
| --- | --- | --- |
| components | 機能固有 UI | 表示と操作を局所化 |
| hooks | React の状態・副作用の合成 | UI から再利用可能な React ロジックを分離 |
| api | endpoint と応答検証 | 通信の詳細を隔離 |
| queries | queryOptions、mutation、キャッシュ制御 | サーバー状態の所有者を明確化 |
| schemas | Zod による境界検証 | 外部データを実行時に確認 |
| types | schema から推論できない型 | 静的契約を明示 |
| domain | 純粋な業務判定 | React・HTTP なしで検証 |
| utils | 純粋な補助関数 | 業務ルールと補助処理を区別 |
| index.ts | 機能外への公開 API | 内部実装を隠す |

## 追加方法

1. 独立した業務目的と変更理由を定義する。
2. 必要なフォルダだけ作る。全階層は必須ではない。
3. API がある場合は契約、schema、通信、Query を定義する。
4. UI を作り、必要な公開 API を index.ts から export する。
5. pages で組み合わせ、router に登録する。
6. 業務判定・UI のテストは対象の隣、横断操作は tests に置く。

## 依存・アンチパターン

shared への依存は許可。他機能は必要な場合のみ公開 API 経由で参照し、循環を禁止する。機能間の調整は pages/app で行う選択肢もある。機能固有の処理を安易に shared に移さない。単なる Query の薄いラッパーや空の domain を強制しない。

[アーキテクチャ](../../cheatsheets/architecture.md) / [コロケーション](../../cheatsheets/colocation.md)
