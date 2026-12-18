import { sessionSchema } from "../schemas/sessionSchema";
import {
  session,
  login,
  logout,
  type Credentials,
} from "../../../shared/api/generated/directory";
export async function getSession() {
  const result = await session();
  if (result.status !== 200) throw Error("セッションを確認できません。");
  return sessionSchema.parse(result.data);
}
export async function loginSession(values: Credentials) {
  const result = await login(values);
  if (result.status !== 200) throw Error("ログインできませんでした。");
  return sessionSchema.parse(result.data);
}
export async function logoutSession() {
  const result = await logout();
  if (result.status !== 200) throw Error("ログアウトできませんでした。");
  return sessionSchema.parse(result.data);
}
