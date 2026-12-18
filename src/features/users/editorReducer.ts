import type { User } from "../../shared/api/generated/directory";

export type EditorTarget = User | "new";

type EditorState =
  | { current: null; pending: null }
  | { current: EditorTarget; pending: EditorTarget | null };

type EditorAction =
  | { type: "select"; target: EditorTarget; dirty: boolean }
  | { type: "keep" }
  | { type: "discard" }
  | { type: "close" };

export const closedEditor: EditorState = { current: null, pending: null };

export function editorKey(target: EditorTarget) {
  return target === "new" ? "new" : `user:${target.id}`;
}

export function editorReducer(state: EditorState, action: EditorAction): EditorState {
  switch (action.type) {
    case "select":
      if (state.current && editorKey(state.current) === editorKey(action.target)) {
        return state;
      }
      if (state.current && action.dirty) {
        return { current: state.current, pending: action.target };
      }
      return { current: action.target, pending: null };
    case "keep":
      return { ...state, pending: null };
    case "discard":
      return state.pending ? { current: state.pending, pending: null } : state;
    case "close":
      return closedEditor;
  }
}
