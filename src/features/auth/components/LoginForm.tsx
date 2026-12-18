import { useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import { z } from "zod";
const schema = z.object({ email: z.email(), password: z.string().min(1) });
type Credentials = z.infer<typeof schema>;
export function LoginForm({
  onLogin,
  error,
}: {
  onLogin: (values: Credentials) => Promise<void>;
  error?: string;
}) {
  const {
    register,
    handleSubmit,
    formState: { errors, isSubmitting },
  } = useForm<Credentials>({ resolver: zodResolver(schema) });
  return (
    <form noValidate onSubmit={handleSubmit(onLogin)}>
      <h1>ログイン</h1>
      <p>
        デモ用メール　demo@example.com
        <br />
        パスワード　demo1234
      </p>
      <label>
        メールアドレス
        <input type="email" autoComplete="username" {...register("email")} />
      </label>
      <label>
        パスワード
        <input
          type="password"
          autoComplete="current-password"
          {...register("password")}
        />
      </label>
      {(errors.email || errors.password) && (
        <p role="alert">メールアドレスとパスワードを入力してください。</p>
      )}
      {error && <p role="alert">{error}</p>}
      <button disabled={isSubmitting}>ログイン</button>
    </form>
  );
}
