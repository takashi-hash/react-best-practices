import { Outlet } from "react-router";
import { useQueryClient } from "@tanstack/react-query";
import { useState } from "react";
import { signOut } from "../features/auth";
export function AppLayout() {
  const client = useQueryClient();
  const [error, setError] = useState(false);
  return (
    <>
      <header>
        <strong>ユーザー管理</strong>
        <button
          onClick={async () => {
            try {
              await signOut();
              client.clear();
            } catch {
              setError(true);
            }
          }}
        >
          ログアウト
        </button>
      </header>
      {error && <p role="alert">ログアウトできませんでした。</p>}
      <Outlet />
    </>
  );
}
