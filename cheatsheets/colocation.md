# コロケーション

[目次](../README.md)

**目的:** 変更理由が同じファイルを近くに置く。

**配置先:** `各コンポーネント・機能フォルダ`

## Best Practices

- 実装とテスト・Story・固有CSSを隣接
- 機能固有型は機能内
- 共通化は契約が安定してから

## Anti-patterns

- 全テストを遠い巨大フォルダに集約
- 全型をsharedへ移動
- 小さな部品にも空フォルダを量産

## 追加手順

1. 適用対象と目的を決める。
2. 上記配置先に必要なファイルを追加し、既存の責務と重複しないことを確認する。
3. 以下の例を参考に設定・実装し、失敗ケースを含めて検証する。
4. 必要な品質ゲートをCIに追加する。

## ログインの仕様を変えるとき、どこを開く？

たとえば「ログインに失敗したときの表示を変える」作業を想像してください。このプロジェクトには次の3ファイルが実際に並んでいます。

```text
src/features/auth/components/
  LoginForm.tsx           ← 利用者が見るフォーム
  LoginForm.stories.tsx   ← Default と Rejected を単独で表示する見本
  LoginForm.test.tsx      ← 入力不足の送信を止めることを確認するテスト
```

まずフォームを直し、隣の Story の Rejected で表示を確認します。送信条件も変えた場合は隣のテストを見直します。「この部品の仕様を知るために開くもの」が同じ場所にある。この置き方が **コロケーション** です。3ファイルを毎回すべて変更する必要はありません。[実際のフォルダ](../src/features/auth/components/) · [Kent C. Dodds「Colocation」](https://kentcdodds.com/blog/colocation)

置き場に迷ったら「このフォームを削除したら、これも一緒に消えるか？」と考えます。専用の Story は隣が自然です。一方、ログイン後に名簿を編集する E2E は認証・画面遷移・ユーザー管理にまたがるので、このリポジトリでは [tests/e2e](../tests/e2e/) に置きます。機能単位にまとめる具体的な構成例も公開されています。[Bulletproof React のプロジェクト構成](https://github.com/alan2207/bulletproof-react/blob/master/docs/project-structure.md)

## 部品専用フォルダを作る場合の例

設定・import等を省略した説明用の抜粋。実行検証は未実施。

```text
Button/
  Button.tsx
  Button.test.tsx
  Button.stories.tsx
  Button.module.css
  index.ts
```

## Checklist

- [ ] 実装とテスト・Story・固有CSSを隣接
- [ ] 機能固有型は機能内
- [ ] 共通化は契約が安定してから

## 参考資料

- https://kentcdodds.com/blog/colocation
