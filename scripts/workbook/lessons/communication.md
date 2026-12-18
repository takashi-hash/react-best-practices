# dependency-management

## 空のフォルダに、別の人と同じ道具をそろえる

「自分のPCでは生成できたのに、同僚のPCでは違うコードになった」という問題を考えます。実装ファイルが同じでも、コードを作る道具の版が違えば結果は変わり得ます。Reactなど自分のプログラムが利用するパッケージを**依存パッケージ**といい、それらを配布・導入するのがnpmです。

| ファイル／場所 | 中をのぞくと | この実習での役割 |
| --- | --- | --- |
| `package.json` | `react`、`orval` の名前、版、実行用の `scripts` | このプロジェクトが直接使うものとコマンドを宣言 |
| `package-lock.json` | 直接使うものに加え、そのパッケージが使う別のパッケージの解決結果 | 導入する組み合わせを再現 |
| `node_modules/` | 実際に導入されたパッケージの中身 | 各端末で上の二ファイルから作る |

!read package.json :: "generate": "orval"

`npm run generate` はこの行の右側の `orval` を、プロジェクトに導入した版で起動します。`npm ci` はロックに従って入れ直すコマンドです。二つのファイルの内容が一致しないと停止するので、依存を更新した人がロックの変更を保存し忘れた場合に気付けます。

**いま確かめる。** 名簿のフォルダで `npm ls orval --depth=0` を実行します。表示された版を `package.json` の `devDependencies` にある `orval` の値と照合してください。これは生成時に使う道具です。生成した通信関数を利用者のブラウザが呼ぶたびにOrvalを起動する仕組みではありません。

# typescript

## 「新しい人を追加する」と「登録済みの人を表示する」の形を分ける

佐藤さんを追加する入力欄には名前とメールしかありません。一覧に戻った佐藤さんには、次の編集で同じ人を指すためのIDもあります。二つとも「人」だから同じ形だと思っていると、追加前の人に対してまだ存在しないIDを読んでしまいます。

!read src/shared/api/generated/directory.ts :: export interface UserInput :: }
!read src/shared/api/generated/directory.ts :: export interface User { :: }

`interface` はデータが持つ項目を宣言します。`name: string` は「nameには文字列が入る」という意味です。ここでは `UserInput` にIDがなく、`User` には文字列の `id` が必須です。これを利用側でも検査できるのがTypeScriptです。

**手元で違いを出す。** 通信関数を生成した作業フォルダで、次のファイルを一時的に `src/type-example.ts` として作り、端末で `npm run typecheck` を実行します。

```ts
import type { User } from "./shared/api/generated/directory";
export const example: User = { name: "佐藤", email: "sato@example.com" };
```

`id` が足りないという型エラーが、実行前に出ます。オブジェクトの先頭に `id: "2",` を足して再実行すると、このエラーは消えます。確認後は自分で作った `src/type-example.ts` を削除します。

一方、外部から返ったJSONにはこの宣言が添付されていません。たとえば `{"id":2}` を受け取っても、型宣言が `"2"` に変換してくれることはありません。だからこの名簿では、通信の返事を使う瞬間にも値の形を調べます。

### 画面で起こり得る三つの状態を型で読む

!read src/features/users/editorReducer.ts :: export type EditorTarget
!read src/features/users/editorReducer.ts :: type EditorState :: pending: EditorTarget | null

縦棒 `|` は「列挙したどれか一つ」です。登録済みの一人なら編集、文字列 `"new"` なら追加、`null` ならフォームを閉じます。「追加中」と「編集中」を別々の真偽値で持つと、両方が真になる矛盾を防ぐ処理が要ります。完成する名簿では current にこの三通りが入り、pending には確認待ちの相手が入ります。未保存の切り替え確認を加える工程で、この型を作ります。

# api-contract-first

## 「追加したい一人」を紙に書いてからAPIにする

APIはほかのプログラムに操作を頼むための窓口です。ここではブラウザが頼む側、名簿の保存先が受ける側です。まず、**どこへ何を送り、何が返ったら成功か**を二人が同じ例で説明できるようにします。

| 一回の追加を分解する | 佐藤さんを追加する具体例 |
| --- | --- |
| 操作と住所 | `POST /api/users`。POSTはここでは新規作成の要求 |
| 送りたい本文 | `{"name":"佐藤","email":"sato@example.com"}`。まだIDを持っていない |
| 成功時の返事の例 | `200` と `{"id":"2","name":"佐藤","email":"sato@example.com"}`。IDの実際の値は保存側が作る |
| 認証が切れたとき | `401`。保存成功としてフォームを閉じない |

手で書いたこの約束を、道具も読めるようにした形式が **OpenAPI** です。`contracts/openapi.json` で `"operationId": "addUser"` を探してください。外側の `/api/users` が住所、`post` が操作です。その中で `requestBody` が送る本文、`responses` が返事を定義します。`$ref` は同じ文書内の型の定義を参照する印です。

!read contracts/openapi.json :: "operationId": "addUser" :: "#/components/schemas/UserInput"

この参照先は入力用の `UserInput` です。保存成功時の本文は `User` なのでIDを含みます。フォームは契約を信頼してそのIDを次の編集に使います。もし相手が `name` を `displayName` に変えたいなら、送り手と受け手がいつ切り替わるかまで合意してから契約を更新します。

# api-code-generation

## Orvalに渡すもの、作られるもの、画面が呼ぶもの

登録・編集のたびにURL、送る項目の型、通信関数を手で三度書くと、メール欄の名前を一か所だけ直し忘れるかもしれません。**Orval** は約束を書いたOpenAPI文書を読み、型と通信関数のファイルを作る開発用のツールです。

!read orval.config.ts :: import { defineConfig :: });

`input` は人が編集する約束のファイル、`target` は道具が書き出す先です。`client: "fetch"` はブラウザ標準の通信処理を使う指定です。初めて導入するときはこの三つを決め、端末で `npm install --save-dev --save-exact orval@8.52.0` を実行してこの教材と同じ版を開発用依存に入れ、`package.json` の `scripts` に `"generate": "orval"` を用意します。本編の作業フォルダでは導入と設定が済んでいます。

1. 端末で `npm run generate` を実行します。設定を読み、`src/shared/api/generated/directory.ts` ができます。
2. そのファイル内で `export const addUser =` を検索します。契約の `operationId` と同じ名前です。引数の `userInput: UserInput` は、名前とメールを一組で渡すという意味です。
3. 自分で書く `src/features/users/api/usersApi.ts` の次の一行を見ます。ここでアプリと生成物がつながります。このファイルは名簿を組み立てる工程で作ります。

!read src/features/users/api/usersApi.ts :: id === undefined ?

**一回の操作で追う。** 新規フォームが `{name: "佐藤", email: "sato@example.com"}` を渡す → ページが保存を頼む → IDがまだないので上の左側の `addUser(input)` を選ぶ → 生成関数が `POST /api/users` を送る。すでにID「1」があれば右側の `editUser(id, input)` で `PUT /api/users/1` を送ります。Orvalを実行するのは事前にコードを作るときです。

!screen 通信関数とワーカーの保存先を確認する :: 生成したファイルを端末で見分ける :: 生成完了のメッセージのあとに directory.ts の保存先を照合します。 :: mockServiceWorker.js はブラウザの模擬通信用です。TypeScriptの通信関数を読むのは directory.ts の方です。

**小実験。** `orval.config.ts` の `target` のファイル名だけを一時的に `directory-example.ts` に変えて再生成してください。隣に同じ操作の関数を持つ別ファイルができます。設定を元に戻し、実験で作った方を削除します。契約や生成設定が入力であることを、出力先の変化で確かめられます。

# mock-driven-development

## 画面が出した本物の要求に、開発用の相手が返事をする

名簿のバックエンドを作る人を待つ間にも、フォームを作って保存の成功と失敗を確認したいとします。画面に固定の配列を直接書くと、通信するコードも失敗時の表示も通りません。MSWはブラウザの通信要求を受け取り、こちらで決めた返事を返せます。

| 画面から送る要求 | 模擬APIの条件 | 画面に返す結果 |
| --- | --- | --- |
| `GET /api/users` | このタブでデモにログイン済み | 保存してある名簿と200 |
| 同じ `GET /api/users` | デモにログインしていない | 401。名簿データは返さない |

!read src/app/mocks/browser.ts :: http.get("/api/users" :: ),

`http.get` は「この住所へのGETが来たら次の関数を使う」という登録です。`list()` が返すのはこのタブに保存した名簿です。`denied()` は401の返事を作ります。画面はどちらの場合も同じ通信関数を呼びます。

**二つのファイルを見分ける。** 先ほど生成した `public/mockServiceWorker.js` は、ブラウザの通信を受け取るためにMSWが用意するファイルです。どんな値や番号を返すかを人が書く場所は、後で作る `src/app/mocks/browser.ts`。アプリの入口で `await worker.start()` が終わるのを待ってから最初のセッション確認を送ります。返事の内容を変えたいときに直すのは後者です。

画面を起動したら「山田 花子」が最初の一人として見えます。これはMSWの初期データです。名簿への追加や編集は同じタブで再読み込みしても残ります。この結果で確かめられるのは本物のフォームと模擬APIの組み合わせです。

# contract-testing

## 200が返ったのに、次の編集ができない例

「登録成功」と出たのに、次にその人を選んでも更新先が分からない。契約を見直すと、保存の返事にはIDが必要でした。番号200だけを見るテストでは、IDが抜けた返事も成功してしまいます。

| 保存先が返す例 | 番号 | 利用側が期待すること |
| --- | --- | --- |
| `{"id":"2","name":"佐藤","email":"sato@example.com"}` | 200 | 登録済みの一人として扱える |
| `{"name":"佐藤","email":"sato@example.com"}` | 200 | IDがないので止める。以後の更新先が決まらない |

!read src/features/users/api/usersApi.test.ts :: it("保存応答にIDがなければ :: rejects.toThrow();

`vi.stubGlobal("fetch", …)` はこのテストの間だけ通信の返事を差し替えます。`Response.json(input)` は入力をそのまま返すのでIDがありません。`rejects.toThrow()` は「保存処理が失敗として終わるはず」という期待です。下の演習のように、IDがあっても数値なら、文字列を期待する側との約束を破ります。

**どこまで確かめたか。** この実装のテストは、利用側が壊れた応答を拒否できるかを確かめます。提供側の新しい版が正しい応答を返すことまで保証するには、同じ期待を実際の提供側に対して実行し、その変更のCIで照合する必要があります。後で名簿APIのファイルを作った段階で `npm test -- src/features/users/api/usersApi.test.ts` を実行すると、欠けたIDを扱う二つのケースを確認できます。
