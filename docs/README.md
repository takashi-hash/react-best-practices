# 教材と設計記録

[アーキテクチャの読み順と、既存コードを使った拡張演習](../cheatsheets/architecture.md#名簿spaを作る順番と配置ガイド)

表の41行は、技術別の40テーマとログインフォームの配置実習に対応します。前半でログインの変更時に開くファイルを比べ、名簿編集ができた段階で、二つのフォームのどこを共通にできるか再び考えます。ライフサイクルの各項目には、該当工程の復習と出口問題があります。

## 実習帳一覧

[React 総合実習帳をダウンロード](https://github.com/takashi-hash/react-best-practices/raw/refs/heads/main/docs/react-workbook.html)。最初に名簿SPAの9工程を表示します。要件を選ぶと、設計の理由・完成時のファイル・確認方法から本編へ進めます。講座検索や予約変更は、条件を変えて考える比較演習です。本編56ページ（41テーマを含む）と個別演習22ページを1ファイルで読めます。

分冊版も利用できます。名簿SPAの実習を進めながら、使い方や設計で迷ったときに残りの2冊を参照できます。

| 教材 | 章数 | 読むタイミング |
| --- | ---: | --- |
| [名簿SPAを作る（HTMLを保存）](https://github.com/takashi-hash/react-best-practices/raw/refs/heads/main/docs/directory-spa-course.html) | 12 | 統合版と同じ9工程。編集の切り替え確認、再試行、E2E 4件、性能計測、CIまで進む。 |
| [開発ツールを使う（HTMLを保存）](https://github.com/takashi-hash/react-best-practices/raw/refs/heads/main/docs/react-tools-guide.html) | 11 | OpenAPI・Orval・MSW・Storybookなど、初めて使うツールを操作画面で確認する。 |
| [Reactの設計を学ぶ（HTMLを保存）](https://github.com/takashi-hash/react-best-practices/raw/refs/heads/main/docs/react-practices-guide.html) | 11 | 状態や定数の置き場に迷ったとき、改善前後のコードと動作を比べる。 |

[純粋関数と定数の置き場](../cheatsheets/functions-and-constants.md)

[最小SPAの設計・実装・検証記録](minimal-spa.md)

[全体目次](../README.md)

## 配置するものと目的

| ファイル例 | 用途 |
| --- | --- |
| `adr/` | 重要な設計判断の履歴 |

## 追加方法・配置ルール

技術早見表はcheatsheetsに置き、ここにはプロジェクト固有の判断を置く。

最小SPAの設計と検証結果は上記の実装記録にまとめる。個別の設計判断を残す場合は adr/ に追加する。

## 関連チートシート

[architecture-decision-records](../cheatsheets/architecture-decision-records.md)

名簿SPAのCIを確認するときは、push後に `git rev-parse --short HEAD` を実行し、GitHub の Actions → SPA quality で同じコミットの実行を選びます。Summary が Success になったら verify を開き、最後の E2E ステップの結果まで確認できます。

コードの解説は `scripts/workbook/code-reading.txt` に置きます。`@パス` は完成時のファイル、`@initial:パス` は切り替え確認の追加前です。開始行・コード中の目印・見出し・解説を縦棒で区切ります。通常は次の開始行までが一まとまりです。生成物を部分的に読む場合は行範囲を指定します。生成時に目印と抜粋の対応を検査します。

教材の再生成には Node.js 26.8.1 と Markdown 3.7 を入れた Python 環境を使い、`python3 scripts/build-workbook.py` を実行します。Gitで取得したリポジトリのルートで実行してください。閲覧にはインストール不要です。

9工程の順序は `scripts/workbook/course-path.json`、判断の理由・対応ファイル・確認方法は `cheatsheets/architecture.md` の表から読みます。名簿分冊の手順が元になり、切り替え確認の追加分は `scripts/workbook/editor-upgrade.html` と実装から両方のHTMLに反映します。生成時には完成ファイルの一覧と教材が直接書き込む内容を照合します。自動生成するAPIとMSWの2ファイルは、実習を通して生成後に比較します。
