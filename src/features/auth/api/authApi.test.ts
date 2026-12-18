import { afterEach, expect, it, vi } from "vitest";
import { getSession } from "./authApi";

afterEach(() => vi.unstubAllGlobals());
it("200でも不正な認証状態を受け入れない", async () => {
  vi.stubGlobal("fetch", async () => Response.json({ authenticated: "false" }));
  await expect(getSession()).rejects.toThrow();
});
