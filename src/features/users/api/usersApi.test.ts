import { afterEach, expect, it, vi } from "vitest";
import { listUsers, saveUser } from "./usersApi";

afterEach(() => vi.unstubAllGlobals());
it("IDのない一覧行を拒否する", async () => {
  const user = { name: "花子", email: "hanako@example.com" };
  vi.stubGlobal("fetch", async () => Response.json([user]));
  await expect(listUsers(new AbortController().signal)).rejects.toThrow();
});
it("保存応答にIDがなければ成功扱いにしない", async () => {
  const input = { name: "花子", email: "hanako@example.com" };
  vi.stubGlobal("fetch", async () => Response.json(input));
  await expect(saveUser({ input })).rejects.toThrow();
});
