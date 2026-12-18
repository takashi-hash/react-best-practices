import { useImperativeHandle, type Ref } from "react";
import { useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import { userSchema } from "../schemas/userSchema";
import type { UserInput } from "../../../shared/api/generated/directory";
export type UserFormStatus = { readonly isDirty: boolean };

export function UserForm({
  ref,
  initial,
  onSave,
  onCancel,
}: {
  ref?: Ref<UserFormStatus>;
  initial?: UserInput;
  onSave: (input: UserInput) => Promise<void>;
  onCancel: () => void;
}) {
  const {
    register,
    handleSubmit,
    formState: { errors, isDirty, isSubmitting },
  } = useForm<UserInput>({
    defaultValues: { name: initial?.name ?? "", email: initial?.email ?? "" },
    resolver: zodResolver(userSchema),
  });
  useImperativeHandle(ref, () => ({ isDirty }), [isDirty]);
  return (
    <form noValidate onSubmit={handleSubmit(onSave)}>
      <h2>{initial ? "ユーザー編集" : "ユーザー追加"}</h2>
      <fieldset disabled={isSubmitting}>
        <label>
          名前
          <input {...register("name")} />
        </label>
        <label>
          メールアドレス
          <input type="email" {...register("email")} />
        </label>
        {(errors.email || errors.name) && (
          <p role="alert">名前と有効なメールアドレスを入力してください。</p>
        )}
        <button disabled={isSubmitting}>保存</button>{" "}
        <button type="button" onClick={onCancel}>
          キャンセル
        </button>
      </fieldset>
    </form>
  );
}
