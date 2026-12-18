import { create } from "zustand";
import type { Credentials } from "../../../shared/api/generated/directory";
import { getSession, loginSession, logoutSession } from "../api/authApi";

export const useSession = create<{ authenticated: boolean }>(() => ({
  authenticated: false,
}));
export async function restoreSession() {
  useSession.setState(await getSession());
}
export async function signIn(values: Credentials) {
  useSession.setState(await loginSession(values));
}
export async function signOut() {
  useSession.setState(await logoutSession());
}
