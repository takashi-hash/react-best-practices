# 共通コンポーネント

**拡張例（この階層は配置ガイドのみ）**

配置先: `src/shared/components/` ｜ [全体目次](../../../README.md)

## 何を何のために置くか

以下のファイル名は追加時の例であり、実装済みではない。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| `ui/Button.tsx` | 汎用操作 |
| `forms/TextField.tsx` | 入力表示 |
| `feedback/Spinner.tsx` | 待機表示 |
| `errors/ErrorBoundary.tsx` | 描画エラー境界 |

## 依存ルール

shared と外部ライブラリ。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. props と children で汎用契約を定義し、利用者操作のテストを追加する。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- 機能 API を直接呼ぶ
- 巨大な条件分岐で全画面対応

## テスト

純粋関数は対象の隣の .test.ts、UI は .test.tsx。機能横断は tests/integration、重要な画面操作は tests/e2e で検証する。設定のみの場合は起動・CI で確認する。

## 下位階層

- [ui/](ui/README.md) — 汎用 UI
- [forms/](forms/README.md) — 共通入力
- [feedback/](feedback/README.md) — 状態表示
- [errors/](errors/README.md) — 描画エラー境界

## 関連チートシート

- [rendering](../../../cheatsheets/rendering.md)

## コロケーションとStorybook

複雑な部品は `Button/Button.tsx`、`Button.test.tsx`、`Button.stories.tsx`、`Button.module.css`、`index.ts` を近くに配置する。小さな部品は単一ファイルでもよい。

- [コロケーション](../../../cheatsheets/colocation.md)
- [Storybook](../../../cheatsheets/storybook.md)

## 分類の基準

ui は Button/Dialog 等の汎用操作、forms はラベルやエラー表示を伴う入力部品、feedback は待機・空・失敗の表示、errors は描画例外の境界。TextField を React Hook Form 専用にする必要はなく、必要なら adapter を分ける。外部 UI ライブラリへの依存は許可するが features/pages/app への依存は禁止。業務固有のフォームは feature に置く。
