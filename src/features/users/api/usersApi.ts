import {
  users,
  addUser,
  editUser,
  type UserInput,
} from "../../../shared/api/generated/directory";
import { userResponseSchema } from "../schemas/userSchema";

export async function listUsers(signal: AbortSignal) {
  const response = await users({ signal });
  if (response.status !== 200) throw Error("一覧を取得できませんでした。");
  return userResponseSchema.array().parse(response.data);
}

export async function saveUser({
  id,
  input,
}: {
  id?: string;
  input: UserInput;
}) {
  const response =
    id === undefined ? await addUser(input) : await editUser(id, input);
  if (response.status !== 200) throw Error("保存できませんでした。");
  return userResponseSchema.parse(response.data);
}
