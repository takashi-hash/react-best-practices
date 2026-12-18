# 状態管理（useState・useReducer）

## 下書きが消える場面から始める

名簿をまだ起動していない段階でも、総合実習帳のこの章では「下書きを残したまま、切り替え先を選ぶ」を操作できます。実際のアプリを組み替える工程は「名簿を操作する」です。

名簿には山田 花子さんがいます。比較する二人目を「ユーザー追加」で登録します。名前は「佐藤」、メールは `sato@example.com` です。検索欄を空にし、山田さんの編集を開いて「山田 春子」と入力します。**ここでは保存しません。**

最初の実装では、佐藤さんの「編集」を押した瞬間に入力欄が「佐藤」に変わりました。山田さんを開き直すと「山田 花子」です。一覧のデータは正しいのに、書きかけの「春子」が消えました。フォームは人が変わると作り直されるからです。そこで「入力が変わっているときだけ、切り替える前に本人に確認する」という要件を加えます。

## useState とは　検索語を一つ覚える

`useState` は、画面が次の描画まで値を覚えておき、操作に応じてその値を更新するReactのHookです。検索欄に `sato` と入力した時点で、覚えたい次の値は `"sato"` と決まります。[UsersPage](../src/pages/UsersPage.tsx) は `const [search, setSearch] = useState("")` とし、入力イベントで `setSearch(e.target.value)` を呼びます。表示行は取得済みの一覧と検索語から毎回 `filter` で計算します。検索語を消せば、もう一度APIを呼ばずに全員が見えます。[React公式「state構造の選択」](https://ja.react.dev/learn/choosing-the-state-structure)

<!-- !read src/pages/UsersPage.tsx :: const [search, setSearch] -->
<!-- !read src/pages/UsersPage.tsx :: value={search} :: onChange={(e) => setSearch(e.target.value)} -->
<!-- !read src/pages/UsersPage.tsx :: const rows = :: ); -->
<!-- !practice search -->

## useReducer とは　書きかけの名前を守る例

`useReducer` は、いまの状態と起きた出来事から、次の状態を決めるReactのHookです。たとえば山田さんの編集画面で「佐藤を編集」を押すと、変更がなければすぐ佐藤さんに切り替わります。書きかけなら山田さんのフォームを残し、破棄してよいかを尋ねます。

この「佐藤さんを選んだ」という出来事が **action（アクション）**、それをReactに渡す関数が **dispatch（ディスパッチ）** です。**reducer（リデューサー）** は現在の状態とactionを受け取り、次の状態を返す純粋関数です。保存や通信はイベントやAPIの処理が担当します。[React公式「stateロジックをリデューサに抽出する」](https://ja.react.dev/learn/extracting-state-logic-into-a-reducer)

### 編集中の人と切り替え先を別々に読む

`current` はいまフォームが表示している人、`pending` は確認の返事を待つ切り替え先です。次の表は山田さんを開いたところから始まります。

| 起きたこと | 次の current | 次の pending | 入力欄に見えるもの |
| --- | --- | --- | --- |
| 何も変えずに佐藤を選ぶ | 佐藤 | なし | すぐに佐藤の初期値 |
| 「山田 春子」と入力して佐藤を選ぶ | 山田 | 佐藤 | 確認の後ろに「山田 春子」が残る |
| 確認で「編集を続ける」を押す | 山田 | なし | 「山田 春子」のまま入力を続けられる |
| もう一度佐藤を選び「破棄して切り替える」を押す | 佐藤 | なし | 佐藤の初期値。山田の一覧行は「山田 花子」のまま |

<!-- !experiment editor-switch -->

### 画面から関数へ一回のクリックをたどる

1. [UserForm](../src/features/users/components/UserForm.tsx) は名前とメールの初期値をReact Hook Formに渡します。`isDirty` は入力がその初期値と違うかを表します。「春子」を元の「花子」に戻せば未変更です。フォームは `useImperativeHandle` でこの真偽値だけを親に公開します。親の `formStatus.current` は開いているフォームへの参照です。行を押した瞬間に参照を読み取るので、親が入力値や変更フラグを別のstateにコピーする必要がありません。
2. 別の行の「編集」が押されると、ページがその時点の真偽値と相手を一緒に渡します。たとえば `dispatch({ type: "select", target: sato, dirty: true })` です。ここで `sato` は選んだ一覧の一人分のデータです。
3. [editorReducer](../src/features/users/editorReducer.ts) が下の条件を評価します。変更があれば `current` を保つためフォームの `key` も同じで、下書きが残ります。`pending` に相手が入ると確認が開きます。

```ts
if (state.current && action.dirty) {
  return { current: state.current, pending: action.target };
}
return { current: action.target, pending: null };
```

4. 「編集を続ける」は `keep` を送り、切り替え先だけを消します。「破棄して切り替える」は `discard` を送り、切り替え先を編集中の人に移します。そのとき初めてフォームの `key` が変わり、佐藤さんの名前とメールで入力を開始します。どちらのボタンも保存APIを呼びません。

ページは `useReducer(editorReducer, closedEditor)` で「だれも開いていない状態」から始まります。戻り値の一つ目が状態、二つ目が `dispatch` です。ページ内の `current: editor` は「状態のcurrentを、この画面ではeditorという変数名で読む」という書き方です。

<!-- !read src/pages/UsersPage.tsx :: const [{ current: editor, pending }, dispatch] -->
### 「佐藤を編集」を押すと、どの行が動くか

まずフォームから変更の有無を読み、選んだ人と一緒に渡します。

<!-- !read src/features/users/components/UserForm.tsx :: useImperativeHandle(ref, -->
<!-- !read src/pages/UsersPage.tsx :: function openEditor :: dirty: formStatus.current -->
次に「山田を編集中、佐藤を選択、変更あり」を次の関数に当てはめます。今回の操作は select です。先に一致した return の位置で、その回の計算は終わります。

<!-- !read src/features/users/editorReducer.ts :: export function editorReducer :: return { current: action.target, pending: null }; -->

このときの戻り値は `{ current: 山田さん, pending: 佐藤さん }` です。次の描画でページが確認を表示します。下の二つのボタンと、同じ名前の case を対にして読みます。

<!-- !read src/pages/UsersPage.tsx :: {pending && ( :: onDiscard={() => dispatch -->
<!-- !read src/features/users/editorReducer.ts :: case "keep": :: return closedEditor; -->
<!-- !read src/pages/UsersPage.tsx :: key={editorKey(editor)} :: initial={editor -->

<!-- !screen 編集の切り替え確認 :: 名簿SPAで山田さんから佐藤さんへ切り替えるときの確認 :: ①「編集を続ける」なら下書きの「山田 春子」が残ります。 :: ②「破棄して切り替える」なら佐藤さんの初期値が開きます。 -->

**完成した名簿で試してみる。** 開発サーバーを `npm run dev` で起動し、表示された住所で `demo@example.com` と `demo1234` を使ってログインします。表の最初の行を試したら山田さんを開き直してから二行目へ進みます。最後にもう一度山田さんを開き、「山田 花子」を確認します。品質チェックの工程まで進んだら、`npm run build` のあと `npm run e2e -- tests/e2e/users/editor-switch.spec.ts` を実行します。切り替え確認の2件が通れば成功です。

## 状態の置き場を決める

| 名簿で覚えるもの | 担当 | 判断の目安 |
| --- | --- | --- |
| 一時的な検索語 | ページの `useState` | 一回の入力から次の値が決まる。結果を共有する要件が加わればURLに置く |
| 編集中の人・確認待ちの相手 | ページの `useReducer` | 同じ「別の人を選ぶ」操作でも、未保存かどうかや確認の返事で次の画面が変わる |
| 入力途中の名前・メール | React Hook Form | 保存・破棄するまでフォームが所有し、初期値との違いも判定できる |
| 保存済みの一覧 | TanStack Query | 保存後に再取得する。表示行は一覧と検索語から計算できる |
| 複数画面が読むログイン状態 | このSPAではZustand | 複数の利用箇所で共有する必要が生まれたときにContextやストアを検討する |

一覧をQueryとストアの両方に保存したり、フォームの入力値をreducerにもコピーしたりすると、一方だけが更新されたときに表示が食い違います。機密情報の扱いにも注意し、公開できる検索条件や非機密の設定と保存先を分けます。

直前の値で次の値が決まるだけなら、`useState` の更新関数も使えます。たとえば複数選択への追加は `setSelectedIds(ids => [...ids, row.id])` と書けます。どの出来事でどう切り替わるかを一か所で読みたくなったときが、reducerを選ぶ目安です。[React公式「一連のstateの更新をキューに入れる」](https://ja.react.dev/learn/queueing-a-series-of-state-updates)

## Checklist

- [ ] 検索語はページに置き、表示行はその場で計算できる
- [ ] 同じ人をもう一度選んでも下書きは残る。別の人を選んだときは変更の有無で挙動が分かれる
- [ ] 破棄を取り消すと下書きが残り、破棄を選んでも保存済みの一覧は変わらない
- [ ] 共有・復元したい検索条件はURL、サーバーのデータはQueryなど、要件に応じて所有者を一つに決める
