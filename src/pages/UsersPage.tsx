import { useEffect, useReducer, useRef, useState } from "react";
import { useQuery } from "@tanstack/react-query";
import {
  UserForm,
  closedEditor,
  editorKey,
  editorReducer,
  usersQuery,
  useSaveUser,
  type EditorTarget,
  type UserFormStatus,
} from "../features/users";
export function UsersPage() {
  const [search, setSearch] = useState("");
  const [{ current: editor, pending }, dispatch] = useReducer(editorReducer, closedEditor);
  const formStatus = useRef<UserFormStatus>(null);
  const list = useQuery(usersQuery);
  const save = useSaveUser();
  const resetSave = save.reset;
  useEffect(() => {
    resetSave();
  }, [editor, resetSave]);
  const rows = list.data?.filter((row) =>
    [row.name, row.email].some((value) =>
      value.toLowerCase().includes(search.trim().toLowerCase()),
    ),
  );
  function openEditor(target: EditorTarget) {
    dispatch({ type: "select", target, dirty: formStatus.current?.isDirty ?? false });
  }
  return (
    <>
      <h1>ユーザー一覧</h1>
      <label>
        ユーザーを検索
        <input
          type="search"
          value={search}
          onChange={(e) => setSearch(e.target.value)}
        />
      </label>
      <button disabled={save.isPending} onClick={() => openEditor("new")}>
        ユーザー追加
      </button>
      {list.isPending && <p>読み込み中…</p>}
      {list.isError && <p role="alert">一覧を取得できませんでした。</p>}
      {rows && (
        <ul>
          {rows.map((row) => (
            <li key={row.id}>
              <span>
                <strong>{row.name}</strong>
                <br />
                {row.email}
              </span>
              <button
                aria-label={row.name + "を編集"}
                onClick={() => openEditor(row)}
                disabled={save.isPending}
              >
                編集
              </button>
            </li>
          ))}
        </ul>
      )}
      {rows?.length === 0 && <p>該当するユーザーはいません。</p>}
      {editor && (
        <UserForm
          key={editorKey(editor)}
          ref={formStatus}
          initial={editor === "new" ? undefined : editor}
          onCancel={() => dispatch({ type: "close" })}
          onSave={async (input) => {
            await save
              .mutateAsync(
                { id: editor === "new" ? undefined : editor.id, input },
                { onSuccess: () => dispatch({ type: "close" }) },
              )
              .catch(() => {});
          }}
        />
      )}
      {editor && save.isError && <p role="alert">保存できませんでした。</p>}
      {pending && (
        <SwitchConfirmation
          target={pending}
          onKeep={() => dispatch({ type: "keep" })}
          onDiscard={() => dispatch({ type: "discard" })}
        />
      )}
    </>
  );
}

function SwitchConfirmation({
  target,
  onKeep,
  onDiscard,
}: {
  target: EditorTarget;
  onKeep: () => void;
  onDiscard: () => void;
}) {
  const ref = useRef<HTMLDialogElement>(null);
  useEffect(() => {
    const dialog = ref.current!;
    dialog.showModal();
    return () => dialog.close();
  }, []);
  return (
    <dialog
      ref={ref}
      aria-labelledby="switch-title"
      aria-describedby="switch-description"
      onCancel={(event) => {
        event.preventDefault();
        onKeep();
      }}
    >
      <h2 id="switch-title">下書きを破棄しますか？</h2>
      <p id="switch-description">
        {target === "new" ? "新しいユーザーの追加" : target.name + "の編集"}に切り替えると、今の入力内容は失われます。
      </p>
      <button type="button" autoFocus onClick={onKeep}>編集を続ける</button>{" "}
      <button type="button" onClick={onDiscard}>破棄して切り替える</button>
    </dialog>
  );
}
