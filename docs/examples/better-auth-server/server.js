import { randomBytes } from "node:crypto";
import { createServer } from "node:http";
import { DatabaseSync } from "node:sqlite";
import { betterAuth } from "better-auth";
import { fromNodeHeaders, toNodeHandler } from "better-auth/node";
import { getMigrations } from "better-auth/db/migration";

const origin = "http://127.0.0.1:4317";
const auth = betterAuth({
  baseURL: origin,
  secret: randomBytes(32).toString("hex"),
  database: new DatabaseSync(":memory:"),
  emailAndPassword: { enabled: true },
});
const { runMigrations } = await getMigrations(auth.options);
await runMigrations();

const handleAuth = toNodeHandler(auth);
const server = createServer(async (req, res) => {
  try {
    const path = new URL(req.url, origin).pathname;
    if (path.startsWith("/api/auth/")) {
      await handleAuth(req, res);
      return;
    }

    if (req.method === "GET" && path === "/api/users") {
      const session = await auth.api.getSession({ headers: fromNodeHeaders(req.headers) });
      res.writeHead(session ? 200 : 401, {
        "Content-Type": "application/json; charset=utf-8",
        "Cache-Control": "no-store",
      });
      res.end(JSON.stringify(session
        ? [{ id: "1", name: "山田 花子" }]
        : { error: "ログインしてください" }));
      return;
    }

    res.writeHead(404).end();
  } catch (error) {
    console.error(error);
    if (!res.headersSent) res.writeHead(500);
    res.end();
  }
});
server.listen(4317, "127.0.0.1", () => console.log("Demo API: " + origin));
