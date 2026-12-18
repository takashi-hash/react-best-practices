import { useState } from "react";
import { LoginForm, signIn } from "../features/auth";
export function LoginPage() {
  const [error, setError] = useState("");
  return (
    <LoginForm
      error={error}
      onLogin={async (values) => {
        try {
          await signIn(values);
        } catch {
          setError("ログインできませんでした。入力内容を確認してください。");
        }
      }}
    />
  );
}
