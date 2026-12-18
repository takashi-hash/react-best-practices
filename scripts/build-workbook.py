"""Combine the three standalone workbooks. Run with python3 scripts/build-workbook.py."""
import base64
import gzip
import json
import re
import subprocess
from html import escape, unescape
from pathlib import Path
from textwrap import dedent

from markdown import Markdown

docs = Path(__file__).resolve().parents[1] / "docs"
books = [
    ("architecture", "最初に読む：名簿アプリの設計", "architecture"),
    ("spa", "名簿SPAを作る", "directory-spa-course"),
    ("tools", "開発ツールを使う", "react-tools-guide"),
    ("design", "Reactの設計を学ぶ", "react-practices-guide"),
]
related = {
    "setup": ["tools/start", "design/colocation"],
    "api": ["tools/openapi", "tools/orval", "tools/msw"],
    "auth": ["design/hooks", "design/effects", "tools/storybook"],
    "users": ["design/state", "design/components", "design/keys", "design/purity"],
    "router": ["tools/msw", "tools/chromium"],
    "walk": ["tools/practice", "design/refs"],
    "retry": ["design/components", "design/testing"],
    "test": ["tools/playwright", "tools/storybook", "tools/cls", "tools/inp", "tools/lcp"],
    "ci": ["tools/practice"],
}
notes = {
    "api": "生成直後はまだ /users を開けません。先に directory.ts と public/mockServiceWorker.js の存在を確認し、ルーターを組み立てる工程でアプリ全体を起動します。",
    "users": "今は名簿APIのテストを実行します。入力チェックは工程6でフォームを開いて試します。",
    "walk": "ログアウト後は同じタブで /users を直接開いてください。保存失敗の実習は再ログインから始めます。",
    "retry": "入力エラーと通信失敗を見分けましょう。無効なメールはフォーム内の検証で止まり、有効な入力で模擬セッションだけが切れた場合は保存要求が401になります。開発者ツールの Network で保存時の PUT を選ぶとステータスを確認できます。",
    "test": "失敗箇所を絞るには、型は npm run typecheck、書き方は npm run lint、禁止された依存は npm run arch、未使用コードは npm run knip を個別に実行します。ブラウザテストだけをやり直す場合は、変更後に npm run build を行ってから npm run e2e を実行します。",
    "ci": "完了判定は、未ログインのリダイレクト、更新後の検索結果、編集の継続と破棄、失敗後の下書きと再送信、ログアウト後のアクセス制限、Actions の verify 成功の6点です。最初に失敗する操作の章へ戻ってください。",
}
documents = {}
chapters = {}
for book, name, filename in books:
    directory = Path(__file__).parent / "workbook" if book == "architecture" else docs
    source = (directory / (filename + ".html")).read_text()
    if book == "spa":
        source = re.sub(r"<!-- reading -->.*?<!-- /reading -->", "", source, flags=re.S)
        source = re.sub(r"<!-- ([a-z-]+) -->.*?<!-- /\1 -->", r"<!-- \1 -->", source, flags=re.S)
        standalone_source = source
    entries = re.findall(r'<section id="([^"]+)"[^>]*>.*?<h[12][^>]*>(.*?)</h[12]>', source, re.S)
    for key, title in entries:
        chapters[book + "/" + key] = name + " ／ " + title
    documents[book] = source

practice_dir = Path(__file__).parent / "workbook"
course = json.loads((practice_dir / "course-path.json").read_text())
core = [route for stage in course for route in stage["core"]]
routes = [route for stage in course for route in stage["core"] + stage["labs"]]
if len(routes) != len(chapters) or set(routes) != set(chapters):
    raise ValueError("Every lesson must have exactly one place in the course")

def short_title(route):
    return re.sub(r"^\d+\. ", "", chapters[route].split(" ／ ")[1])

# Reading notes follow source boundaries, not the terminal wrapper's line numbers.
# A marker in each range makes outdated explanations fail the build.
readings = {}
for entry in (practice_dir / "code-reading.txt").read_text().splitlines():
    if entry.startswith("@"):
        name = entry[1:]
        readings[name] = []
    elif entry:
        readings[name].append(entry.split("|", 3))

def annotated_ranges(name, lines):
    entries = readings[name]
    for index, (positions, marker, title, text) in enumerate(entries):
        first, _, last = positions.partition("-")
        start = int(first)
        end = int(last) if last else (
            int(entries[index+1][0].split("-")[0])-1 if index+1 < len(entries) else len(lines))
        code = "\n".join(lines[start-1:end]).rstrip()
        if not 1 <= start <= end <= len(lines) or marker not in code:
            raise ValueError(f"Revise {name} lines {start}-{end} for {marker}")
        yield start, end, title, text, code

def numbered_code(code, first):
    # The gutter uses CSS so copying the code never includes the line numbers.
    return "\n".join(f'<span class="read-line" data-number="{i}">{escape(line)}</span>'
                     for i, line in enumerate(code.split("\n"), first))

def reading_card(block, show_code, visible=None):
    start, end, title, text, code = block
    if visible:
        start, end = max(start, visible[0]), min(end, visible[1])
    line = str(start) if start == end else f"{start}–{end}"
    snippet = f'<pre><code>{numbered_code(code, start)}</code></pre>' if show_code else ""
    return (f'<div class="line-note"><b><span>{line}行</span>{escape(title)}</b>'
            f'{snippet}<p>{escape(text)}</p></div>')

def reading_summary(name, contents):
    if name.endswith(".png"):
        _, title, text = readings[name][0]
        return f'<p class="line-note"><b>{escape(title)}</b>　{escape(text)}</p>'
    blocks = list(annotated_ranges(name, contents.decode().splitlines()))
    return ('<details class="file-tour"><summary>コードを順に読む　'
            f'{len(blocks)}か所</summary>' +
            "".join(reading_card(block, True) for block in blocks) + '</details>')

def source_figure(match):
    """Quote the lines the reader is asked to inspect, from the actual project."""
    file, first, *last = match[1].split(" :: ")
    lines = (docs.parent / file).read_text().splitlines()
    def locate(marker, start):
        matches = [i for i in range(start, len(lines)) if marker in lines[i]]
        if not matches:
            raise ValueError(f"{file}: missing excerpt marker {marker}")
        return next((i for i in matches if lines[i].strip() == marker), matches[0])
    start = locate(first, 0)
    end = locate(last[0], start) if last else start
    if end - start > 18:
        raise ValueError(f"{file}: excerpt is too long to match the explanation")
    code = dedent("\n".join(lines[start:end + 1]))
    notes = "".join(reading_card(block, False, (start + 1, end + 1)) for block in annotated_ranges(file, lines)
                    if block[0] <= end + 1 and block[1] >= start + 1)
    if not notes:
        raise ValueError(f"Excerpt needs a note: {file} {first}")
    position = str(start + 1) if start == end else f"{start + 1}–{end + 1}"
    return (f'\n<figure class="source-lines"><figcaption><code>{escape(file)}</code> '
            f'<span>{position}行</span></figcaption><pre><code>{numbered_code(code, start + 1)}</code></pre>{notes}</figure>\n')

screens = dict(re.findall(
    r'<figure class="spa-shot"><figcaption><strong>([^<]+)</strong></figcaption>'
    r'<button[^>]*>(<img[^>]+>)', documents["spa"]))
story_image = base64.b64encode((practice_dir / "media/login-story.png").read_bytes()).decode("ascii")
screens["LoginFormの表示見本"] = (f'<img loading="lazy" width="1090" height="930" src="data:image/png;base64,{story_image}" '
                                'alt="ログインフォームのStorybook。①左側のRejected、②フォームのエラー、③Controlsのerror欄">')
switch_image = base64.b64encode((practice_dir / "media/editor-switch.png").read_bytes()).decode("ascii")
screens["編集の切り替え確認"] = (f'<img loading="lazy" width="1320" height="1035" src="data:image/png;base64,{switch_image}" '
                               'alt="名簿SPAの切り替え確認。①編集を続ける、②破棄して切り替える。同じ画面の名前欄には山田 春子">')

def screen_figure(match):
    shot, caption, *steps = match[1].split(" :: ")
    legend = "".join(f"<li>{escape(step)}</li>" for step in steps)
    return (f'\n<figure class="screen-proof"><figcaption>{escape(caption)}</figcaption>'
            f'<button class="zoom-screen" type="button" aria-label="{escape(caption)}を拡大">{screens[shot]}</button>'
            f'<ol>{legend}</ol></figure>\n')

def show_examples(text):
    text = re.sub(r"^!read (.+)$", source_figure, text, flags=re.M)
    return re.sub(r"^!screen (.+)$", screen_figure, text, flags=re.M)

documents["architecture"] = show_examples(documents["architecture"])

# Keep each chapter's original styles and working demos in its own document.
style = """<style>body>aside,body>nav,body>header,.wrap>nav,.pager{display:none!important}main,.wrap{margin:0 auto!important;width:100%!important;max-width:1050px!important;display:block!important}.course-note{padding:12px 16px;background:#e7f3ec;color:#17392d;border-left:4px solid #367452}.course-note a{margin-right:12px}section{scroll-margin:0}</style>"""
for key, links in related.items():
    source = documents["spa"]
    start = source.index(f'<section id="{key}">')
    end = source.index("</section>", start)
    footer = source.find("<footer>", start, end)
    if footer >= 0:
        end = footer
    note = '<aside class="course-note"><strong>この工程と一緒に読む</strong><p>' + "".join(
        f'<a href="#" data-go="{link}">{escape(chapters[link].split(" ／ ")[1])}</a>' for link in links
    ) + "</p>" + escape(notes.get(key, "")) + "</aside>"
    documents["spa"] = source[:end] + note + source[end:]
for book in documents:
    documents[book] = documents[book].replace("</html>", style + "</html>")
# Put prerequisites and checkpoints where the learner needs them.
def insert_before(book, chapter, marker, content):
    source = documents[book]
    start = source.index(f'<section id="{chapter}"')
    position = source.index(marker, start, source.index("</section>", start))
    documents[book] = source[:position] + content + source[position:]

insert_before("spa", "setup", '<div class="block">', "<p><b>進め方</b>　ここから実装を始めます。ページ末尾の「本編の続き」で次の作業へ進みます。各ファイル名を開き、上から1枠ずつ実行してください。ツール単独の実習に寄る場合は別の端末・別の空フォルダを使います。「本編に戻る」で元の工程に戻ったら、最初の端末で pwd を実行し、末尾が directory-course か確認します。</p>")
insert_before("spa", "ci", '<div class="block"><button class="copy">コピー</button><pre data-kind="git">', "<p>まず上の quality.yml の枠を開いて保存してください。git status --short --untracked-files=all で .github/workflows/quality.yml が見えることを確認します。初めてのGitでコミット時に本人情報を求められたら、このフォルダで git config user.name と git config user.email のそれぞれの後に自分の名前・メールを引用符付きで指定して再実行してください。GitHub側はREADME・ライセンスを追加せず空で作ります。HTTPSの認証を求められたら、設定済みのGit認証または GitHub CLI の gh auth login と gh auth setup-git を使います。</p>")
documents["design"] = documents["design"].replace(
    "次の実習：名簿SPAを空のフォルダから作る（HTMLを保存）",
    "名簿SPAの本編に戻る",
)
# Put the explanation beside the code the learner is about to write.
guides = {}
for record in (practice_dir / "file-guides.tsv").read_text().splitlines():
    file, purpose, guide = record.split("\t")
    guides[file] = (purpose, guide)
file_summary = r'(<details><summary>)([^<]+)(</summary>)(?=<div class="block"><button class="copy">コピー</button><pre data-kind="write">)'
summaries = re.findall(file_summary, documents["spa"])
if {file for _, file, _ in summaries} != guides.keys():
    raise ValueError("Every file-writing step needs a matching reading guide")
def explain_file(match):
    opening, file, closing = match.groups()
    purpose, guide = guides[file]
    return (opening + file + f'<span class="file-job">{escape(purpose)}</span>' + closing
            + f'<p class="file-reading">{escape(guide)}</p>')
documents["spa"] = re.sub(file_summary, explain_file, documents["spa"])

# The reader first builds the unguarded form, reproduces the loss and then edits that same app.
def project_write_step(match):
    name, explanation = match[1].split(" :: ")
    path = docs.parent / name
    command = f"mkdir -p {Path(name).parent}\ncat > {name} <<'FILE_END'\n{path.read_text().rstrip()}\nFILE_END"
    return (f'<details><summary>{escape(name)}</summary><p class="file-reading">{escape(explanation)}</p>'
            f'<div class="block"><button class="copy">コピー</button><pre data-kind="write"><code>{escape(command)}</code></pre></div></details>')

upgrade = (practice_dir / "editor-upgrade.html").read_text()
upgrade = re.sub(r"^!write (.+)$", project_write_step, upgrade, flags=re.M)
switch_test = "!write tests/e2e/users/editor-switch.spec.ts :: 編集を続ける・破棄する・元の値に戻す・新規作成中の切り替えを確認します。"
switch_step = re.sub(r"^!write (.+)$", project_write_step, switch_test)
documents["spa"] = documents["spa"].replace("<!-- upgrade -->", upgrade).replace("<!-- switch-test -->", switch_step)

# Both books use the same course order, chapter files and acceptance checks.
architecture = docs.parent / "cheatsheets/architecture.md"
reading_path = architecture.read_text().split("## 名簿SPAを作る順番と配置ガイド", 1)[1]
rows = [[cell.strip() for cell in line.strip("|").split("|")]
        for line in reading_path.splitlines() if re.match(r"^\| [1-9] ", line)]
if len(rows) != len(course):
    raise ValueError("One architecture row required per course stage")
stage_for = {route: number for number, stage in enumerate(course, 1) for route in stage["core"]}
stage_files = {}
for number, (label, question, why, links, check) in enumerate(rows, 1):
    paths = re.findall(r"\]\(\.\./([^)]+)\)", links)
    if not label.startswith(f"{number} ") or not paths or not all((docs.parent / f).is_file() for f in paths):
        raise ValueError(f"Check project references in {label}")
    stage_files[number] = paths

# The standalone workbook is also the source for the original file-writing steps.
# Replace only marked generated fragments, so re-running the builder is idempotent.
standalone = standalone_source
plan = ""
for i, key in enumerate(["brief", "owners"], 1):
    label, question, why, _, check = rows[i-1]
    next_key = "owners" if i == 1 else "setup"
    next_title = course[i]["goal"]
    plan += (f'<section id="{key}"><h1>{course[i-1]["goal"]}</h1><h2>{question}</h2><p>{why}</p>'
             f'<p>確認　{check}</p><p>{course[i-1]["case"]}</p><details><summary>考え方を確認する</summary>'
             f'<p>{course[i-1]["evidence"]}</p></details><p>この工程は設計の練習です。ファイルは工程3から作ります。</p>'
             f'<footer><a href="#{next_key}">次へ　{next_title}</a></footer></section>')
measure = documents["architecture"].split('<section id="measure">', 1)[1].split("</section>", 1)[0]
measure = measure.replace("次のテーマで待ち時間と記録の読み方を確かめたら、", "数値を記録したら、")
fragments = {
    "plan-links": '<a href="#brief">工程1　要件を決める</a><a href="#owners">工程2　状態と部品を分ける</a>',
    "plan": plan,
    "measure-link": '<a href="#measure">工程8　性能計測</a>',
    "measure": '<section id="measure">' + measure + '<footer><a href="#ci">次へ　GitHub Actions</a></footer></section>',
    "upgrade": re.sub(r'<p><a href="#themes/.*?</a></p>', '<p>useReducer は、今の状態と起きた操作から次の状態を決めるReactのHookです。dispatch は起きた操作を渡す関数です。</p>', upgrade),
    "switch-test": switch_step,
}
for name, body in fragments.items():
    marker = f"<!-- {name} -->"
    if standalone.count(marker) != 1:
        raise ValueError(f"Missing or repeated standalone marker: {name}")
    standalone = standalone.replace(marker, marker + body + f"<!-- /{name} -->")

# Index final paths by the chapter that creates them. Some files are intentionally
# replaced during the editing exercise. Compare only the last version with the SPA.
chapter_paths = {}
initial_sources = {}
written = {}
for key in related:
    part = documents["spa"].split(f'<section id="{key}">', 1)[1].split("</section>", 1)[0]
    chapter_paths[key] = []
    for block in re.findall(r'<pre data-kind="write"><code>(.*?)</code></pre>', part, re.S):
        command = unescape(block)
        match = re.search(r"cat > (\S+) <<'FILE_END'\n(.*?\n)FILE_END", command, re.S)
        if match:
            path, contents = match[1], match[2].encode()
        else:
            packed = re.search(r"writeFileSync\('([^']+)'.*?Buffer.from\('([^']+)'", command, re.S)
            if not packed:
                raise ValueError(f"Unknown write command in {key}")
            path, contents = packed[1], gzip.decompress(base64.b64decode(packed[2]))
        chapter_paths[key].append(path)
        if path in written:
            initial_sources[path] = written[path]
        written[path] = contents
for path, contents in written.items():
    if (docs.parent / path).read_bytes() != contents:
        raise ValueError(f"Final workbook contents differ from {path}")
generated = ["src/shared/api/generated/directory.ts", "public/mockServiceWorker.js"]
chapter_paths["api"].extend(generated)
tracked = subprocess.check_output(["git", "ls-files"], cwd=docs.parent, text=True).splitlines()
project = {f for f in tracked if not f.endswith(".md") and f.split("/")[0] not in {"docs", "scripts", "cheatsheets"}}
if missing := project ^ (set(written) | set(generated)):
    raise ValueError(f"Check SPA coverage: {sorted(missing)}")

# Attach the same notes in both editions. Keep copyable commands untouched.
if readings.keys() != project | {"initial:" + file for file in initial_sources}:
    raise ValueError("Each SPA file and pre-upgrade version needs its own reading notes")

def annotate_writes(source):
    def write_note(match):
        name = match[2]
        initial = name in initial_sources and name not in seen
        seen.add(name)
        key = "initial:" + name if initial else name
        contents = initial_sources[name] if initial else written[name]
        return match[1] + "<!-- reading -->" + reading_summary(key, contents) + "<!-- /reading -->"
    seen = set()
    source = re.sub(
        r'(<details><summary>([^<]+)(?:<span class="file-job">[^<]*</span>)?</summary>'
        r'(?:<p class="file-reading">[^<]*</p>)?)'
        r'(?=<div class="block"><button class="copy">コピー</button><pre data-kind="write">)',
        write_note, source)
    if seen != written.keys() or source.count("<!-- reading -->") != sum(map(len, chapter_paths.values())) - len(generated):
        raise ValueError("Missing file explanations")
    api = source.index('<section id="api">')
    pos = source.index('<h2>操作画面', api, source.index('</section>', api))
    auto = '<h2>自動生成したファイルで読む場所</h2><p>次の2ファイルは生成済みです。手で書き換えず、抜粋と照らし合わせてください。</p>'
    for name in generated:
        auto += f'<p><code>{name}</code></p>' + reading_summary(name, (docs.parent/name).read_bytes())
    source = source[:pos] + "<!-- reading -->" + auto + "<!-- /reading -->" + source[pos:]
    hint = ("<!-- reading --><p><b>コードの読み方</b>　ファイル名の内側にある「コードを順に読む」を開くと、"
            "処理のまとまりごとに行番号・コード・解説が並びます。行番号はファイルの先頭を1と数えます。"
            "端末で実行するのは、解説の下の「コピー」が付いた枠だけです。"
            "同じ名前のファイルを後で作り直すときは、<code>cat &gt;</code> で内容全体が置き換わります。</p><!-- /reading -->")
    return source.replace('<details><summary>package.json', hint + '<details><summary>package.json', 1)

note_css = "<style>" + (practice_dir/"code-reading.css").read_text() + "</style>"
standalone = annotate_writes(standalone).replace("</html>", "<!-- reading -->" + note_css + "<!-- /reading --></html>")
documents["spa"] = annotate_writes(documents["spa"])


def chapter_link(dest, label):
    return f'<a href="#{dest}" data-go="{dest}">{escape(label)}</a>'

index = []
for key, paths in chapter_paths.items():
    if not paths:
        continue
    stage = stage_for["spa/" + key]
    files = "".join(f'<li><code>{escape(f)}</code>　{"自動生成" if f in generated else escape(guides[f][0]) if f in guides else "編集切り替えの追加"}</li>' for f in paths)
    index.append(f'<details><summary>工程{stage}　{short_title("spa/" + key)}（{len(paths)}件）</summary>'
                 f'<ul>{files}</ul>{chapter_link("spa/" + key, "この手順を開く →")}</details>')
documents["architecture"] = documents["architecture"].replace("<!-- project files -->", "".join(index))

# Arrows here describe a sequence of actions, not a TypeScript import graph.
flows = {
    "setup": ("ブラウザに画面が届くまで", [
        ("index.html", "ブラウザが最初に開く文書。Reactを表示する場所と入口を指定する。"),
        ("src/main.tsx", "ルーターを組み立てる際に作る入口。必要な準備を済ませて画面を描く。"),
        ("画面", "開発中はViteがファイルを配信する。この時点では依存の準備まででよい。")]),
    "api": ("仕様を変えたとき、どこに伝わる？", [
        ("contracts/openapi.json", "送る項目と返る項目を定義する。API仕様を変えるときの編集先。"),
        ("Orval", "npm run generate を実行すると、契約を読んでコードを作る。"),
        ("shared/api/generated/directory.ts", "生成された通信関数と型を機能側が使う。手で直すと次の生成で上書きされる。")]),
    "auth": ("ログインボタンを押したあと", [
        ("LoginForm.tsx", "入力を検証し、メールとパスワードを親へ渡す。"),
        ("LoginPage.tsx → signIn", "ページが送信を受け取り、認証を依頼する。失敗したらページがエラーを渡す。"),
        ("auth/api/authApi.ts", "生成関数で通信し、成功ステータスと応答の形を確認する。"),
        ("auth/hooks/useSession.ts", "成功時に共有ストアを更新する。画面はログイン状態をここから読む。")]),
    "users": ("名前を編集して「保存」を押したあと", [
        ("UserForm.tsx", "入力中の名前を保持し、Zodで検証する。"),
        ("UsersPage.tsx → useSaveUser", "編集対象のIDと入力をまとめ、mutateAsync に渡す。usersMutations.ts が saveUser を呼ぶ。"),
        ("users/api/usersApi.ts", "IDがあれば編集、なければ追加の通信関数を呼ぶ。"),
        ("usersMutations.ts", "成功時に一覧のキャッシュを無効化する。表示中の一覧が再取得される。")]),
    "router": ("起動時の順番 ── まだログイン状態が分からない間", [
        ("main.tsx → worker.start()", "先にMSWを起動し、この教材のAPIへの通信に応答できるようにする。"),
        ("restoreSession()", "模擬サーバーに今のセッションを問い合わせ、認証状態を復元する。"),
        ("reportWebVitals()", "画面を表示する前に、CLS・INP・LCPの観測を登録する。値の読み方は工程8で扱う。"),
        ("AppProviders → AppRoutes", "準備が済んだらRouterとQueryの利用環境を用意し、URLに対応する画面を選ぶ。")]),
    "walk": ("検索欄に sato と入力すると", [
        ("UsersPage の search", "利用者が入力した文字列だけを覚える。"),
        ("取得済みの一覧 → filter", "名前・メールを検索語と照合する。この操作でAPIを再度呼ぶ必要はない。"),
        ("表示する rows", "一致した行を表示する。検索語を消せば元の一覧が表示される。")]),
    "retry": ("失敗しても下書きが残る理由", [
        ("UserForm → 保存", "下書きをフォームに持ったまま親へ送信する。"),
        ("usersApi → 401", "通信の失敗をエラーとして返す。成功時の「閉じる」処理は実行されない。"),
        ("同じフォームから再送信", "模擬認証を復元して保存。成功して初めてフォームが閉じ、更新した一覧が見える。")]),
    "test": ("一つの機能を異なる距離から確かめる", [
        ("部品を開く", "Storybookでログインフォームの通常・拒否状態を見比べる。"),
        ("境界を確かめる", "Vitestで入力不足や不正なAPI応答を試す。失敗箇所を部品や関数まで絞れる。"),
        ("画面を通して確かめる", "Playwrightで実際にログインして編集する。部品同士のつなぎ間違いを見つける。")]),
    "ci": ("ローカルで通った変更がGitHubでも動くか", [
        ("git push", "変更と .github/workflows/quality.yml を同じリポジトリに送る。"),
        ("Actions → verify", "新しい環境で依存を入れ、再生成・検査・ビルド・E2Eを実行する。"),
        ("コミット番号と結果", "手元と同じコミットで Success を確認。失敗時は最初の赤い工程を開く。")]),
}

def architecture_figure(chapter):
    title, steps = flows[chapter]
    cards = "".join(f"<li><b>{escape(name)}</b><span>{escape(text)}</span></li>" for name, text in steps)
    figure = f'<figure class="architecture-flow"><figcaption>{escape(title)}</figcaption><ol>{cards}</ol></figure>'
    if chapter == "router":
        figure += """<figure class="architecture-flow"><figcaption>/users を開いたときの分岐</figcaption>
        <p><code>app/router/guards/RequireAuth.tsx</code> が共有ストアの authenticated を読む。</p>
        <div class="branches"><p><b>false → /login</b><br>Navigate がログイン画面へ案内する。名簿は描画しない。</p>
        <p><b>true → Outlet</b><br>保護された子ルートへ進み、AppLayout の中に UsersPage を表示する。</p></div>
        <p>ログインしたのに名簿に進まないときは認証状態とルートを確認します。名簿まで進んで一覧取得が失敗したときは users の通信処理を確認します。</p></figure>"""
    return figure

diagram_style = """<style>.architecture-flow{margin:18px 0;padding:16px;background:#fff;border:1px solid #abc7b7;border-radius:8px}.architecture-flow figcaption{font-weight:700}.architecture-flow ol{padding:0;display:flex;gap:20px;list-style:none}.architecture-flow li,.branches p{position:relative;flex:1;min-width:0;background:#edf5ee;padding:12px;border-radius:6px;overflow-wrap:anywhere}.architecture-flow li+li:before{content:'→';position:absolute;left:-18px;color:#32694d}.architecture-flow li span{display:block;font-size:.92em;margin-top:.4em}.branches{display:flex;gap:12px}@media(max-width:760px){.architecture-flow ol,.branches{flex-direction:column}.architecture-flow li+li:before{content:'↓';left:12px;top:-22px}.branches p{margin:0}}</style>"""
documents["spa"] = documents["spa"].replace("</html>", diagram_style + "</html>")
chapter_openings = {
    "api": "名簿への追加を頼むとき、ブラウザはどの住所に、どんな値を送ればよいでしょう。APIは別のプログラムに操作を頼む窓口です。今回は「POST /api/users に名前とメールを送ると、IDが付いた人が返る」という約束をOpenAPI形式で書きます。Orvalはそのファイルを読み、あとで画面から呼べるTypeScriptの関数を作る道具です。まず約束を書き、次に生成された関数を自分で探します。",
    "auth": "ログインボタンが押されるまでに分かるのは「必要な欄に入力があるか」です。そのメールとパスワードで入れるかは、送った相手の返事を待たないと分かりません。そこで入力を集める部品と、返事を読む通信処理を分けます。Zodは実際の値が条件に合うか調べる道具、Zustandは複数の画面が同じログイン状態を読めるようにする道具です。この段階では、通信とフォームをテストから呼びます。",
    "users": "画面にはまだ「山田 花子」が並び、編集中の欄にだけ「山田 春子」と入っています。二つの値を別々に扱うため、入力途中の値を覚えるReact Hook Form、入力条件を確かめるZod、取得済みの一覧を覚えて読み直すTanStack Queryを使います。これから保存先に送る値と、その返事を表示する場所をファイルにしていきます。",
    "router": "ログイン部品と名簿部品を作っても、URLを開いた人にどちらを出すかはまだ決まっていません。ルーターは住所から画面を選ぶ役、ガードは進む条件を確かめる役です。もう一つ、通信すると返事をくれる相手が必要です。ここではMSWという道具を使って、その相手をブラウザ内に用意します。三つをつないだら、初めて名簿を起動します。",
    "test": "開発サーバーを止めた端末で作業します。ログインの失敗文を見比べたいときは、部品だけを開くStorybookが使えます。条件の組み合わせはコードを呼ぶVitestで、クリックして次の画面へ進めるかはブラウザを操作するPlaywrightで確かめます。各ファイルの下に、どの失敗を見つけるための設定かを示しています。",
}
checkpoints = {
    "setup": "npm ci が終了し、package.json と package-lock.json がある。まだ画面は開かない。",
    "api": "生成された directory.ts の addUser と public/mockServiceWorker.js を確認する。",
    "router": "ログイン前に /users を開くと /login に移る。",
    "walk": "検索・追加・編集後、編集中の継続と破棄の両方を試し、ログアウトする。",
    "retry": "401でも入力が残り、模擬セッションを戻すと同じ入力で再送信できる。",
}
for chapter in related:
    checkpoint = checkpoints.get(chapter, rows[stage_for["spa/" + chapter]-1][-1])
    panel = architecture_figure(chapter) + f'<p class="course-note"><b>完了の目印</b>　{escape(checkpoint)}</p>'
    if chapter == "users":
        panel = ('<aside class="course-note"><b>直前の保存経路をファイルにする</b><p>スキーマとAPIを先に書き、そのAPIを使う取得・更新処理、フォーム、最後にそれらを読むページを作ります。初めは別の行を選ぶと下書きが消えます。工程6でこの問題を再現し、切り替え確認を足します。</p>'
                 '<a href="#themes/state-management~useReducer" data-go="themes/state-management~useReducer">useReducer とは？　書きかけの名前を守る例で学ぶ</a></aside>')
    opening = rf'(<section id="{chapter}"><h1>.*?</h1>)(<p>.*?</p>)'
    def introduce(match):
        intro = f'<p>{escape(chapter_openings[chapter])}</p>' if chapter in chapter_openings else match[2]
        return match[1] + intro + panel
    documents["spa"], count = re.subn(opening, introduce, documents["spa"], count=1, flags=re.S)
    if not count:
        raise ValueError(f"Missing opening paragraph for {chapter}")
exercise = reading_path.split("## 拡張演習：検索件数を表示する", 1)[1]
lines = []
for line in exercise.splitlines():
    if line.startswith("**受け入れ条件**"):
        lines.append("<p><b>受け入れ条件</b>" + escape(line.split("**")[-1]) + "</p>")
    elif re.match(r"^[1-4]\. ", line):
        lines.append("<p>" + re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r"\1", escape(line)) + "</p>")
    elif line.strip().startswith("{rows"):
        lines.append("<pre><code>" + escape(line.strip()) + "</code></pre>")
    elif line.startswith("設計レビュー"):
        lines.append("<p>" + escape(line) + "</p>")
insert_before("spa", "ci", '<h2>操作画面', '<details><summary>CIが通った後の拡張演習：検索件数を表示する</summary>' + "".join(lines) + "</details>")
# Keep the explanations in the lesson where their design decision arises.
sheet_dir = docs.parent / "cheatsheets"
sheets = {f.relative_to(sheet_dir).with_suffix("").as_posix(): f for f in sheet_dir.rglob("*.md")}
lessons = {}
for entry in (Path(__file__).parent / "workbook/topic-lessons.tsv").read_text().splitlines():
    sheet, route, question, answer = entry.split("\t")
    if sheet in lessons or route not in chapters:
        raise ValueError(f"Invalid topic assignment: {sheet}, {route}")
    lessons[sheet] = (route, question, answer)
if sheets.keys() != lessons.keys():
    raise ValueError(f"Update topic assignments for {sheets.keys() ^ lessons.keys()}")

activities = {}
for record in (practice_dir / "topic-practice.tsv").read_text().splitlines():
    key, phase, *activity = record.split("\t")
    if key in activities or len(activity) not in (4, 7):
        raise ValueError(f"Invalid activity: {key}")
    activities[key] = (phase, activity)
variants = {}
for record in (practice_dir / "project-variants.tsv").read_text().splitlines():
    key, *variant = record.split("\t")
    variants[key] = variant
models = json.loads((practice_dir / "practice-code.json").read_text())
if set(activities) != set(lessons):
    raise ValueError("Every inline lesson needs a practical activity")
if set(models) != {key for key, (_, values) in activities.items() if len(values) == 4}:
    raise ValueError("Every code exercise needs an executable model")

transfer = {}
for line in (practice_dir / "transfer.tsv").read_text().splitlines():
    key, question, reasoning = line.split("\t")
    if key in transfer:
        raise ValueError(f"Duplicated transfer exercise: {key}")
    transfer[key] = (question, reasoning)
if set(transfer) != set(lessons):
    raise ValueError("Every topic must test transfer to a changed requirement")
sequence = [key for route in core for key in lessons if lessons[key][0] == route]
if len(sequence) != len(sheets):
    raise ValueError("Core path is missing a cheatsheet topic")

def practice_panel(key):
    phase, values = activities[key]
    nodes = "".join(f"<li>{escape(node)}</li>" for node in values[:3])
    number = sequence.index(key)
    panel = f'<figure class="scenario"><figcaption>この場面の流れ：{phase}</figcaption><ol>{nodes}</ol></figure><p>{escape(values[3])}</p>'
    if key in models:
        code, goal, (before, after) = models[key]
        expected = json.dumps(goal, ensure_ascii=False, separators=(",", ":"))
        panel += (f'<div class="practice-code" data-goal="{escape(expected, quote=True)}"><small>この判断を切り出した JavaScript 演習。初期コードを実行してから編集します。</small>'
                  f'<label>編集するコード<textarea spellcheck="false" rows="{max(5,len(code.splitlines())+1)}">{escape(code)}</textarea></label>'
                  f'<p>変更後の目標：<code>{escape(expected)}</code></p><button class="execute">実行する</button> <button class="restore">初期値に戻す</button><output aria-live="polite"></output><details><summary>変更箇所のヒント</summary><p><code>{escape(before)}</code> を <code>{escape(after)}</code> に変更して再実行します。</p></details></div>')
    else:
        right, wrong, feedback = values[4:]
        options = [(right, "その判断で進めます。" + lessons[key][2]), (wrong, "もう一度考えてみましょう。" + feedback)]
        if number % 2:
            options.reverse()
        panel += '<div class="practice-choice">' + "".join(f'<button data-feedback="{escape(msg, quote=True)}">{escape(text)}</button>' for text,msg in options) + '<output aria-live="polite"></output></div>'
    if key in variants:
        file, task, old, new, observe = variants[key]
        if old not in (docs.parent / file).read_text():
            raise ValueError(f"Update the exercise for {file}")
        panel += (f'<details><summary>完成したSPAでも試す：{escape(task)}</summary>'
                  f'<p>名簿の実装と品質チェックのファイルがそろったら、作業フォルダで <code>{escape(file)}</code> を開き、次の1か所を変更して保存します。</p>'
                  f'<p>変更前</p><pre><code>{escape(old)}</code></pre><p>変更後</p><pre><code>{escape(new)}</code></pre>'
                  f'<p>{escape(observe)}</p><p>検証後は変更前に戻してから次の演習へ進みます。</p></details>')
    followup, reasoning = transfer[key]
    panel += (f'<div class="transfer"><b>条件を変えて考える</b><p>{escape(followup)}</p>'
              f'<details><summary>判断の根拠と照合する</summary><p>{escape(reasoning)}</p></details></div>')
    return panel

# The syllabus is also the coverage check for the standalone lessons.
syllabus = re.findall(r"^\| ([^|]+?) \| \[[^\]]+\]\(([^)#]+)\.md(?:#[^)]*)?\) \|$", sheets["README"].read_text(), re.M)
names = {key: name for name, key in syllabus}
intros = dict((key, (subtitle, meaning)) for key, subtitle, meaning in
              (line.split("\t") for line in (practice_dir / "theme-intros.tsv").read_text().splitlines()))
if names.keys() != intros.keys() or len(syllabus) != len(names) + 1:
    raise ValueError("Check the syllabus against the theme pages")
theme_pages = {}
after = {}
worked = {}
opening_section = documents["architecture"].split('<section id="brief">', 1)[1].split("</section>", 1)[0]
term_aliases = {
    "design-map": "全体図 設計図 技術体系 React SPA 判断基準 設計の順序",
    "requirements": "要件 受け入れ条件",
    "useState": "setState ユースステート",
    "useReducer": "reducer dispatch action リデューサー レデューサー ディスパッチ ユースリデューサー",
}
term_links = [
    ("architecture/brief~" + key, unescape(label), term_aliases.get(key, ""))
    for key, label in re.findall(r'<h[12]\b[^>]*data-term="([^"]+)"[^>]*>([^<]+)</h[12]>', opening_section)
]

def index_hook_headings(key, content):
    def bookmark(match):
        label, hook = match[1], match[2]
        term_links.append((f"themes/{key}~{hook}", unescape(label), term_aliases.get(hook, "")))
        return f'<h2 id="{hook}" data-term="{hook}" tabindex="-1">{label}</h2>'
    return re.sub(r"<h2>((use[A-Z][A-Za-z0-9]*)[^<]*)</h2>", bookmark, content)

cache_walkthrough = (practice_dir / "query-walkthrough.html").read_text()
editor_walkthrough = (practice_dir / "editor-walkthrough.html").read_text()
editor_source = (docs.parent / "src/features/users/editorReducer.ts").read_text()
editor_js = subprocess.run(
    ["node", "--input-type=module", "-e",
     "import {stripTypeScriptTypes} from 'node:module'; import {readFileSync} from 'node:fs'; "
     "process.stdout.write(stripTypeScriptTypes(readFileSync(0, 'utf8')));"],
    input=editor_source, capture_output=True, text=True, check=True).stdout
editor_walkthrough = editor_walkthrough.replace("/* EDITOR_REDUCER */", editor_js)
for manuscript in sorted((practice_dir / "lessons").glob("*.md")):
    parts = re.split(r"^# ([a-z-]+)\n", manuscript.read_text(), flags=re.M)
    for key, body in zip(parts[1::2], parts[2::2]):
        if key in worked:
            raise ValueError(f"Duplicate worked lesson: {key}")
        if body.strip() == "!sheet state-management":
            body = sheets[key].read_text().split("\n", 1)[1].split("\n## Checklist", 1)[0]
            body = re.sub(r"\[([^\]]+)\]\((?!https?://)[^)]+\)", r"\1", body)
            body = re.sub(r"<!-- (![^\n]+) -->", r"\1", body)
            body = body.replace("!practice search", practice_panel(key))
        body = body.replace("!experiment query-cache", cache_walkthrough)
        body = body.replace("!experiment editor-switch", editor_walkthrough)
        content = Markdown(extensions=["tables", "fenced_code", "sane_lists"]).convert(show_examples(body))
        worked[key] = index_hook_headings(key, content)
if set(worked) != set(intros) | {"login-files"}:
    raise ValueError("Each syllabus row needs a worked example of its own")
linked_hooks = set(re.findall(r'data-go="([^"]+~use[A-Z][A-Za-z0-9]*)"', documents["spa"]))
if missing := linked_hooks - {dest for dest, _, _ in term_links}:
    raise ValueError(f"No definition heading for {sorted(missing)}")

# Link each concept to the chapter that writes the actual example.
file_steps = {}
for chapter, paths in chapter_paths.items():
    for path in paths:
        file_steps.setdefault(path, []).append("spa/" + chapter)
scope_notes = {
    "feature-flags": "拡張例。現行の名簿に公開切り替えの仕組みはありません。フォームを呼ぶ位置で導入を検討します。",
    "architecture-decision-records": "記録の練習。下の検索処理から、端末で絞り込む理由と見直す条件を書きます。",
    "memoization": "導入の判断。現在の一覧は表示のたびに計算します。useMemo や React Compiler の導入は前提にしていません。",
    "observability": "現在はブラウザのConsoleで確認します。外部への送信や本番監視は拡張例です。",
    "design-system": "今はフォームごとに部品を定義しています。共有のデザインシステムに進む条件を考えます。",
    "contract-testing": "このテストで確かめるのはフロント側の応答検証です。実サーバーとの整合性検査は別途必要です。",
    "ci-cd": "このプロジェクトで自動実行する範囲はCIまでです。本番へのデプロイは含みません。",
    "test-driven-development": "仕様変更を例に、失敗するテストを先に書く練習です。演習後は元の条件に戻します。",
}

def project_context(key, number):
    question = lessons[key][1] if key != "login-files" else "ログインフォームの変更と一緒に、何を確認する？"
    paths = list(dict.fromkeys(re.findall(r'<figure class="source-lines"><figcaption><code>([^<]+)</code>', worked[key])))
    if not paths:
        raise ValueError(f"Missing project example for {key}")
    items = []
    for path in paths:
        links = []
        for route in file_steps[path]:
            stage = stage_for[route]
            label = f"工程{stage}" + ("で更新" if route != file_steps[path][0] else "で作成")
            links.append(chapter_link(route, label))
        items.append(f'<li><code>{escape(path)}</code>　{" → ".join(links)}</li>')
    preview = any(stage_for[file_steps[path][-1]] > number for path in paths)
    note = "この先で作る完成例です。今は下の抜粋で考え、作成は本編の順に進めてください。" if preview else ""
    return (f'<div class="project-example"><b>名簿で考える</b>　{escape(question)}'
            f'<ul>{"".join(items)}</ul>{escape(scope_notes.get(key, ""))}{note}</div>')

def add_theme(key, parent, title, subtitle, meaning, content):
    route = "themes/" + key
    chapters[route] = "テーマ実習 ／ " + title
    after.setdefault(parent, []).append(route)
    number, stage = next((i, s) for i, s in enumerate(course, 1) if parent in s["core"])
    shortcuts = [f'<a href="#{dest}" data-go="{dest}">{escape(dest.split("~")[1])} とは</a>'
                 for dest, _, _ in term_links if dest.split("~")[0] == route]
    jump_links = '<p class="term-shortcuts">' + '　'.join(shortcuts) + '</p>' if shortcuts else ""
    theme_pages[route] = (f'<section id="{key}" hidden><article class="lesson inline-topics" data-sheet="{key}">'
                          f'<header><p class="course-step">工程 {number} ／ {escape(stage["goal"])}</p>'
                          f'<h1>{escape(title)}</h1><p class="subtitle">{escape(subtitle)}</p>{jump_links}</header>'
                          f'<p class="definition">{escape(meaning)}</p>{project_context(key, number)}<div class="worked">{worked[key]}</div>{content}</article></section>')

add_theme("login-files", "spa/auth", syllabus[0][0], "ログインフォームで学ぶコロケーション",
          "コロケーションは、一緒に読む・変えるファイルを近くに置く考え方です。ログインの表示とテストの位置を比べます。",
          '')
topic_groups = {}
topic_css = """<style>.inline-topics{margin:30px 0;padding:18px;background:#eff5ee;border-radius:10px;color:#183a32}.inline-topics details{display:block;background:white;margin:8px 0;padding:12px;border:1px solid #baccc1;border-radius:7px}.inline-topics summary{cursor:pointer;overflow-wrap:anywhere}.inline-topics pre,.sheet-table{overflow-x:auto;max-width:100%}.inline-topics table{border-collapse:collapse}.inline-topics th,.inline-topics td{padding:6px;text-align:left;border:1px solid #baccc1}.inline-topics ul,.inline-topics ol{padding-left:1.6em}.inline-topics code{overflow-wrap:anywhere}</style>"""
for sheet, (route, question, answer) in lessons.items():
    first, body = sheets[sheet].read_text().split("\n", 1)
    title = first.removeprefix("# ").strip()
    if sheet == "state-management":
        body = "## Checklist" + body.split("\n## Checklist", 1)[1]
    body = re.sub(r"\[([^\]]+)\]\((?!https?://)[^)]+\)", r"\1", body)
    body = re.sub(r"^(?:目次|全体目次|ライフサイクル目次).*$", "", body, flags=re.M)
    body = re.sub(r"^(- )\[ \] ", r"\1□ ", body, flags=re.M)
    body = re.sub(r"^\x60{3}mermaid\n.*?^\x60{3}", "仕様 → 設計 → API契約・UI → 統合 → 品質検証 → 公開 → 監視 → 次の仕様", body, flags=re.M | re.S)
    rendered = Markdown(extensions=["tables", "fenced_code", "sane_lists"]).convert(body)
    rendered = re.sub(r'<a href="[^"]*\.md(?:#[^"]*)?">([^<]*)</a>', r"\1", rendered)
    rendered = rendered.replace("<table>", '<div class="sheet-table"><table>').replace("</table>", "</table></div>")
    if sheet in intros:
        subtitle, meaning = intros[sheet]
        activity = '' if sheet == "state-management" else '<h2>自分で確かめる</h2>' + practice_panel(sheet)
        content = activity + f'<details><summary>{escape(title)}の設計メモ・関連する例</summary>{rendered}</details>'
        add_theme(sheet, route, names[sheet], subtitle, meaning, content)
        continue
    if sheet == "README":
        continue
    panel = (f'<details data-sheet="{escape(sheet)}"><summary>{escape(question)}</summary>'
             f'<p>{escape(answer)}</p>{practice_panel(sheet)}<details><summary>{escape(title)}の設計メモ</summary>{rendered}</details></details>')
    topic_groups.setdefault(route, []).append(panel)
for route, panels in topic_groups.items():
    book, key = route.split("/")
    start = documents[book].index(f'<section id="{key}"')
    end = documents[book].index("</section>", start)
    footer = documents[book].find("<footer>", start, end)
    position = end if footer < 0 else footer
    documents[book] = (documents[book][:position] + '<div class="inline-topics"><h2>工程の復習</h2>'
                       + "".join(panels) + "</div>" + documents[book][position:])
practice_script = (practice_dir / "practice-runtime.html").read_text()
practice_style = """<style>.scenario{margin:14px 0}.scenario ol{display:flex;gap:22px;padding:0;list-style:none}.scenario li{position:relative;flex:1;background:#e0eee4;padding:10px;min-width:0}.scenario li+li:before{content:'→';position:absolute;left:-19px}.practice-code textarea{display:block;width:100%;box-sizing:border-box;font:15px/1.5 monospace}.inline-topics output{display:block;margin:8px 0;font-weight:bold;overflow-wrap:anywhere}.practice-choice button{margin:3px;white-space:normal;max-width:100%}@media(max-width:740px){.scenario ol{flex-direction:column}.scenario li+li:before{content:'↓';left:10px;top:-24px}}</style>"""
for book in documents:
    documents[book] = documents[book].replace("</html>", topic_css + practice_style + practice_script + "</html>")

for number, stage in enumerate(course, 1):
    for route in stage["core"] + stage["labs"]:
        book, key = route.split("/")
        source = documents[book]
        start = source.index(f'<section id="{key}"')
        end = source.index("</section>", start)
        part = source[start:end]
        if book == "tools" and route in core:
            part = re.sub(r'<span class="k">\d+ / \d+</span>', "", part)
        heading = re.search(r"<h([12])[^>]*>.*?</h\1>", part, re.S)
        is_core = route in core
        intro = (f'<p class="course-step">工程 {number} ／ {escape(stage["goal"])}'
                 + ("</p>" if is_core else " ／ 個別演習</p>"))
        if "<!-- course step -->" in part:
            part = part.replace("<!-- course step -->", intro, 1)
        else:
            part = part[:heading.start()] + intro + re.sub(r"(>)[0-9]+\. ", r"\1", heading.group()) + part[heading.end():]
        if route == stage["core"][0] and book != "architecture":
            end_heading = re.search(r"</h[12]>", part).end()
            end_intro = part.index("</p>", end_heading) + len("</p>")
            bridge = f'<details><summary>{escape(stage["heading"])}</summary><p>{escape(stage["bridge"])}</p></details>'
            part = part[:end_intro] + bridge + part[end_intro:]
        # Old standalone chapter footers used a different reading order. Keep citations.
        part = re.sub(r'<footer>.*?</footer>', lambda m: re.sub(
            r'<a [^>]*(?:href="#|data-go=|href="[^"]*directory-spa-course\.html)[^>]*>.*?</a>', "", m.group()), part, flags=re.S)
        if not is_core:
            part += '<footer><button onclick="parent.document.getElementById(&quot;resume&quot;).click()">本編に戻る</button></footer>'
        documents[book] = source[:start] + part + source[end:]

# Interleave the actual pages with the build steps. Both navigation paths use this order.
menu = []
for number, stage in enumerate(course, 1):
    stage["core"] = [item for parent in stage["core"] for item in [parent, *after.get(parent, [])]]
    menu.append(f'<h2><span>{number:02}</span>{escape(stage["goal"])}</h2>')
    for route in stage["core"]:
        subtitle = intros.get(route.removeprefix("themes/"), ("", ""))[0] if route.startswith("themes/") else ""
        menu.append(f'<a href="#{route}" data-keywords="{escape(subtitle, quote=True)}">{escape(short_title(route))}</a>')
    if stage["labs"]:
        menu.append('<details><summary>個別演習</summary>' + "".join(
            f'<a href="#{route}">{escape(short_title(route))}</a>' for route in stage["labs"]) + '</details>')
core = [route for stage in course for route in stage["core"]]
documents["themes"] = ('<!doctype html><html lang="ja"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
    + topic_css + practice_style + '<style>body{font:17px/1.8 system-ui,sans-serif;color:#183a32;margin:auto;max-width:850px;padding:0 16px}h1{font-size:2rem;margin:.2em 0}.subtitle{font-size:1.35rem;margin:0}header{border-bottom:2px solid #689782;padding-bottom:1em}button{font:inherit;cursor:pointer}footer{margin:2em 0}pre{overflow:auto}section[hidden]{display:none}</style><main>'
    + "".join(theme_pages.values()) + '</main>' + practice_script + '</html>')
reading_style = ("<style>" + (practice_dir / "reading.css").read_text() + "</style>"
                 + note_css + (practice_dir / "reading.html").read_text())
for book in documents:
    documents[book] = documents[book].replace("</html>", reading_style + "</html>")

stage_ends = {stage["core"][-1]: stage for stage in course}
for i, route in enumerate(core):
    book, key = route.split("/")
    content = ""
    if route in stage_ends:
        stage = stage_ends[route]
        content += (f'<div class="course-note"><strong>この工程の出口問題</strong><p>{escape(stage["case"])}</p>'
                    f'<details><summary>答えと確認方法</summary><p>{escape(stage["evidence"])}</p></details></div>')
    if i + 1 < len(core):
        following = core[i + 1]
        content += f'<footer><a href="#" data-go="{following}">本編の続き：{escape(short_title(following))} →</a></footer>'
    start = documents[book].index(f'<section id="{key}"')
    end = documents[book].index("</section>", start)
    documents[book] = documents[book][:end] + content + documents[book][end:]

# The opening map links to the same lessons, in the same nine stages, as the main menu.
map_lessons = {route: (number, short_title(route))
               for number, stage in enumerate(course, 1) for route in stage["core"]}
for dest, label, _ in term_links:
    map_lessons[dest] = (map_lessons[dest.split("~")[0]][0], label)

def map_reading(match):
    links = []
    for dest in match[1].split():
        if dest not in map_lessons:
            raise ValueError(f"Unknown design map destination: {dest}")
        number, label = map_lessons[dest]
        links.append(f'<a href="#{dest}" data-go="{dest}"><span>工程{number}</span> {escape(label)}</a>')
    return "<template>" + "".join(links) + "</template>"

opening_map = re.sub(r"<!-- read (.+?) -->", map_reading, (practice_dir / "design-map.html").read_text())
# The first view follows the same nine stages as the sidebar. The generic cases
# remain accessible as a separate exercise without changing the project's path.
buttons, panels = [], []
for number, (label, question, why, _, check) in enumerate(rows, 1):
    stage = course[number-1]
    tag = label.split(" ", 1)[1]
    active = number == 1
    buttons.append(f'<button type="button" aria-pressed="{str(active).lower()}" aria-controls="decision-{number}">'
                   f'<span>{number:02}</span>{escape(tag)}</button>')
    paths = "".join(f'<code>{escape(f)}</code>' for f in stage_files[number])
    links = []
    for dest in stage["core"]:
        if dest.startswith("themes/"):
            continue
        title = short_title(dest)
        if dest == "architecture/brief":
            dest, title = "architecture/brief~requirements", "名簿SPAの演習を最初から読む"
        links.append(chapter_link(dest, title + " →"))
    panels.append(f'<div id="decision-{number}" class="decision" {"" if active else "hidden"}>'
                  f'<p class="course-step">工程 {number}　{escape(stage["goal"])}</p><h2>{escape(question)}</h2>'
                  f'<p>{escape(why)}</p><b>完成時の対応ファイル</b><div class="locations">{paths}</div>'
                  f'<p class="proof"><b>確かめ方</b>　{escape(check)}</p>'
                  f'<div class="destinations">{"".join(links)}</div></div>')
overview = (practice_dir / "roadmap.html").read_text().replace("<!-- buttons -->", "".join(buttons)).replace("<!-- decisions -->", "".join(panels))
opening_map = overview.replace("<!-- comparison -->", opening_map)
documents["architecture"] = documents["architecture"].replace("<!-- design map -->", opening_map, 1)
html = """<!doctype html><html lang="ja"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>React 総合実習帳</title>
<style>READER_CSS</style>
<header>
  <a href="#architecture/brief~design-map" id="map-home">
    <svg aria-hidden="true" width="35" height="35" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round">
      <path d="M12 6Q7 3 2 5v14q5-2 10 1 5-3 10-1V5q-5-2-10 1v14"/>
    </svg>
    <strong>React 総合実習帳</strong><span>全体図</span>
  </a>
  <div id="position"><span></span><progress aria-label="教材内の現在位置"></progress></div>
  <button id="toggle" aria-controls="toc" aria-expanded="false">目次・検索</button>
  <button id="resume" hidden>本編に戻る</button>
  <button id="prev">前へ</button><button id="next">次へ</button>
</header>
<nav id="toc" aria-label="工程別の目次">
  <div class="toc-search" role="search">
    <label for="toc-query">章・用語を検索</label>
    <svg aria-hidden="true" width="18" height="18" viewBox="0 0 20 20" stroke="currentColor" stroke-width="1.7" fill="none"><circle cx="8" cy="8" r="6"/><path d="M12 12l6 6"/></svg>
    <input id="toc-query" type="search" placeholder="useReducer、MSW など" autocomplete="off" aria-controls="toc-results">
    <span id="toc-count" role="status"></span>
  </div>
  <ul id="toc-results" aria-label="検索結果" hidden></ul>MENU
</nav><main></main>
<script>const documents=DOCUMENTS, titles=TITLES;
const core=CORE, stages=STAGES, topicRoutes=TOPIC_ROUTES, routes=Object.keys(titles),frames=new Map(),positions=new Map();
const termLinks=TERM_LINKS;
let current=null,currentHash=null,lastSpa=core[0];
const toc=document.querySelector('nav'), toggle=document.querySelector('#toggle'),resume=document.querySelector('#resume');
const lessonLinks=[...toc.querySelectorAll(':scope > a, :scope > details a')];
function keyNow(){const [key,topic]=location.hash.slice(1).split('~');return Object.hasOwn(topicRoutes,topic)?topicRoutes[topic]:routes.includes(key)?key:core[0]}
function revealLesson(){
  if(toc.hasAttribute('data-searching') || !toc.clientHeight)return;
  const link=toc.querySelector('[aria-current]');
  if(!link)return;
  const top=link.getBoundingClientRect().top;
  if(top<toc.querySelector('.toc-search').getBoundingClientRect().bottom || top+link.offsetHeight>toc.getBoundingClientRect().bottom){
    toc.scrollTop+=top-toc.getBoundingClientRect().top-toc.clientHeight/2;
  }
}
function menu(open){
  toc.classList.toggle('open',open);
  toggle.setAttribute('aria-expanded',String(open));
  if(open)revealLesson();
}
// In narrow layouts, keep links to headings beside the current lesson in the main menu.
function showPageLinks(buttons){
  toc.querySelector('.page-links')?.remove();
  if(!buttons.length)return;
  const links=document.createElement('div');
  links.className='page-links';
  links.setAttribute('role','group');
  links.setAttribute('aria-label','このページの内容');
  for(const target of buttons){
    const button=document.createElement('button');
    button.type='button';
    button.textContent=target.textContent;
    button.onclick=()=>{
      menu(false);
      target.click();
    };
    links.append(button);
  }
  toc.querySelector('[aria-current]').after(links);
  revealLesson();
}
toggle.onclick=()=>menu(!toc.classList.contains('open'));
document.getElementById('map-home').onclick=event=>{
  if(event.metaKey||event.ctrlKey||event.shiftKey||event.altKey)return;
  event.preventDefault();menu(false);go(event.currentTarget.hash.slice(1));
};
function go(key){
  if(!key || !Object.hasOwn(titles,key.split('~')[0]))return;
  if(location.hash!=='#'+key){location.hash=key;return}
  const frame=frames.get(keyNow().split('/')[0]);
  if(frame)display(frame);
}
function display(frame){const key=keyNow(),[book,id]=key.split('/');if(frame!==frames.get(book))return;
const chapter=frame.contentDocument?.getElementById(id);if(!chapter)return;
for(const section of frame.contentDocument.querySelectorAll('main section[id]'))section.hidden=section.id!==id;
showPageLinks(frame.contentWindow.arrangeLesson(chapter));
const topic=location.hash.split('~')[1];
const target=topic&&chapter.querySelector('[data-term="'+CSS.escape(topic)+'"]');
const panel=topic&&frame.contentDocument.querySelector('[data-sheet="'+CSS.escape(topic)+'"]');
if(target){target.focus({preventScroll:true});target.scrollIntoView({block:'start'})}
else if(panel){if(panel.tagName==='DETAILS')panel.open=true;panel.scrollIntoView({block:'start'})}
else frame.contentWindow.scrollTo(0,positions.get(currentHash)||0);
frame.title=target?.textContent||toc.querySelector('[aria-current]')?.textContent||titles[key];
if(target)document.title=frame.title+'｜React 総合実習帳'}
function update(){const key=keyNow(),[book]=key.split('/');
if(current){const previous=frames.get(current.split('/')[0]);if(previous)positions.set(currentHash,previous.contentWindow.scrollY)}
currentHash=location.hash||'#'+key;
const currentStageVisited=current!==null;current=key;if(core.includes(key))lastSpa=key;else if(!currentStageVisited)lastSpa=stages.find(s=>s.labs.includes(key)).core.at(-1);
resume.hidden=core.includes(key);resume.onclick=()=>go(lastSpa);resume.title=titles[lastSpa];
for(const link of lessonLinks){if(link.hash==='#'+key)link.setAttribute('aria-current','page');else link.removeAttribute('aria-current')}
document.title=(toc.querySelector('[aria-current]')?.textContent||titles[key])+'｜React 総合実習帳';menu(false);
const reading=core.includes(key)?core:stages.find(s=>s.labs.includes(key)).labs;
const step=reading.indexOf(key);
const progress=document.querySelector('#position progress');
progress.max=reading.length;
progress.value=step+1;
document.querySelector('#position span').textContent=(core.includes(key)?'本編':'個別演習')+'　'+(step+1)+' / '+reading.length;
prev.title=step>0?titles[reading[step-1]]:'';
next.title=step+1<reading.length?titles[reading[step+1]]:'';
prev.disabled=step===0;next.disabled=step===reading.length-1;
prev.onclick=()=>go(reading[step-1]);next.onclick=()=>go(reading[step+1]);
const active=toc.querySelector('[aria-current]');if(active?.closest('details'))active.closest('details').open=true;
revealLesson();
for(const [name,frame] of frames)frame.hidden=name!==book;
if(frames.has(book)){display(frames.get(book));return}
const frame=document.createElement('iframe');frames.set(book,frame);frame.title=toc.querySelector('[aria-current]')?.textContent||titles[key];frame.onload=()=>{display(frame);frame.contentDocument.addEventListener('click',ev=>{const a=ev.target.closest('a');if(!a)return;
let dest=a.dataset.go;const href=a.getAttribute('href')||'';if(!dest&&href.startsWith('#')&&titles[book+'/'+href.slice(1)])dest=book+'/'+href.slice(1);
if(!dest&&href.endsWith('/directory-spa-course.html'))dest=lastSpa;
if(dest){ev.preventDefault();ev.stopImmediatePropagation();go(dest)}else if(/^https?:/.test(href)&&!a.download){a.target='_blank';a.rel='noopener'}},true)};
frame.srcdoc=documents[book];document.querySelector('main').append(frame)}
</script>
TOC_SEARCH_SCRIPT
<script>onhashchange=update;update();</script></html>"""
def js(value):
    return json.dumps(value, ensure_ascii=False).replace("<", r"\u003c")
html = html.replace("READER_CSS", (practice_dir / "reader.css").read_text())
html = html.replace("MENU", "".join(menu)).replace("TOPIC_ROUTES", js({key: ("themes/" + key if key in intros else value[0]) for key, value in lessons.items()})).replace("CORE", js(core)).replace("STAGES", js(course)).replace("TITLES", js(chapters)).replace("TERM_LINKS", js(term_links)).replace("TOC_SEARCH_SCRIPT", (practice_dir / "toc-search.html").read_text()).replace("DOCUMENTS", js(documents))
(docs / "directory-spa-course.html").write_text(standalone)
(docs / "react-workbook.html").write_text(html)
