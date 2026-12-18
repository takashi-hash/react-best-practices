# Reactで純粋関数と定数をどこに置くか

まず「この仕様が変わったら、一緒に直すのはどの画面・機能か」を考えます。フォルダ名はこのプロジェクトの配置方針です。React 自体が決めているのは、レンダー中に props や state を書き換えず、同じ入力から同じ表示を計算できるようにすることです。

## 公開資料ではどう説明されているか

- **React 公式のルール**。React はレンダーを複数回実行できます。同じ props・state・context から同じ表示を計算し、保存リクエストのような副作用はイベントハンドラなどで実行します。検索結果を作るために props の配列を直接並べ替えると、呼び出し元のデータまで変えてしまいます。[React 公式「Components and Hooks must be pure」](https://react.dev/reference/rules/components-and-hooks-must-be-pure)
- **ファイル配置の選択肢**。React の旧公式 FAQ は、機能やルートごとにまとめる方法と、ファイルの種類ごとにまとめる方法をどちらも紹介しています。特定のディレクトリ構成は必須とされていません。[React 旧公式 FAQ「File Structure」](https://legacy.reactjs.org/docs/faq-structure.html)
- **コミュニティで提案されている慣習**。Kent C. Dodds は、変更や削除を一緒に行うコードを利用箇所の近くに置く「コロケーション」を説明しています。Bulletproof React は機能単位のフォルダに機能固有のコードをまとめる具体例です。[Colocation](https://kentcdodds.com/blog/colocation) · [Bulletproof React の構成例](https://github.com/alan2207/bulletproof-react/blob/master/docs/project-structure.md)

## このプロジェクトに当てはめると

次の表は、この考え方を名簿アプリに適用した配置例です。

| 使い道 | 最初の置き場 | この名簿アプリでの例 |
| --- | --- | --- |
| 画面内で完結する計算 | コンポーネント内。名前を付けて切り出すなら同じファイルの関数 | 入力した名前・メールで一覧を絞り込む |
| 同じ機能の複数画面で使う変換 | `features/users/utils/` | 名簿とユーザー選択画面で検索条件を共有する場合 |
| 機能固有の業務判断 | `features/users/domain/` | 将来「このユーザーを編集できるか」という業務ルールが増えた場合 |
| 一か所の設定・定数 | その設定を使うモジュール | 一覧のキャッシュキーは `usersQueries.ts` の `usersQuery` に置く |
| 機能をまたぎ、意味も変更理由も共通 | 変換は `shared/utils/`、定数は `shared/constants/` | 全画面の日付表示を同じ方針で変更する場合 |

## 名簿を検索する例

[UsersPage の実装](../src/pages/UsersPage.tsx)では入力文字列を state に持ち、検索結果をレンダー時に計算しています。この計算を単体でテストしたくなったら、たとえば次の純粋関数に切り出せます。

```ts
function matchesUser(user: { name: string; email: string }, search: string) {
  const query = search.trim().toLowerCase();
  return [user.name, user.email].some(value => value.toLowerCase().includes(query));
}
```

画面では `const rows = list.data?.filter(user => matchesUser(user, search));` と呼びます。関数は引数を変更せず、同じ引数なら同じ真偽値を返します。テストではメールが `hanako@example.com` のとき、検索語 `" EXAMPLE "` なら true、`"sato"` なら false と確認できます。検索結果を別の state にコピーする必要はありません。

一方、「保存」を押してサーバーを更新する処理には副作用があります。このアプリではフォームの送信から mutation を呼びます。React の state やライフサイクルを使わない検索関数には Hook を作る必要はありません。

## 定数にするタイミング

[一覧クエリの定義](../src/features/users/queries/usersQueries.ts)はキーと取得処理をひとまとめにしています。利用側が同じ定義を参照すれば、画面ごとにキーを書き写さずに済みます。

たとえば「検索結果の表示上限」が仕様に加わったら、その画面ファイルのコンポーネントの外に `const MAX_VISIBLE_USERS = 20;` と置けます。別機能の「履歴を20件残す」は変更理由が異なるため、別々に管理します。一方、検索結果の件数は入力で変わるため、コンポーネント内で毎回計算する値です。`const` は再代入を防ぐ宣言であり、それだけで共通定数になるわけではありません。

関連資料：[コロケーション](colocation.md) · [共通定数の配置例](../src/shared/constants/README.md) · [React 公式：コンポーネントを純粋に保つ](https://ja.react.dev/learn/keeping-components-pure)
