import { setupWorker } from "msw/browser";
import { http, HttpResponse } from "msw";
import { userSchema, type User } from "../../features/users";
const authenticated = () => sessionStorage.getItem("demo.session") === "yes";
const denied = () => new HttpResponse(null, { status: 401 });
const list = (): User[] =>
  JSON.parse(
    sessionStorage.getItem("demo.users") ??
      '[{"id":"1","name":"山田 花子","email":"hanako@example.com"}]',
  );
const save = (users: User[]) =>
  sessionStorage.setItem("demo.users", JSON.stringify(users));
export const worker = setupWorker(
  http.get("/api/session", () =>
    HttpResponse.json({ authenticated: authenticated() }),
  ),
  http.post("/api/session", async ({ request }) => {
    const body = await request.json();
    if (
      !body ||
      typeof body !== "object" ||
      !("email" in body && "password" in body) ||
      body.email !== "demo@example.com" ||
      body.password !== "demo1234"
    )
      return denied();
    sessionStorage.setItem("demo.session", "yes");
    return HttpResponse.json({ authenticated: true });
  }),
  http.delete("/api/session", () => {
    sessionStorage.removeItem("demo.session");
    return HttpResponse.json({ authenticated: false });
  }),
  http.get("/api/users", () =>
    authenticated() ? HttpResponse.json(list()) : denied(),
  ),
  http.post("/api/users", async ({ request }) => {
    if (!authenticated()) return denied();
    const input = userSchema.safeParse(await request.json());
    if (!input.success) return new HttpResponse(null, { status: 400 });
    const user = { ...input.data, id: crypto.randomUUID() };
    save([...list(), user]);
    return HttpResponse.json(user);
  }),
  http.put("/api/users/:id", async ({ params, request }) => {
    if (!authenticated()) return denied();
    const input = userSchema.safeParse(await request.json());
    if (!input.success) return new HttpResponse(null, { status: 400 });
    const rows = list();
    const index = rows.findIndex((row) => row.id === params.id);
    if (index < 0) return new HttpResponse(null, { status: 404 });
    rows[index] = { ...rows[index], ...input.data };
    save(rows);
    return HttpResponse.json(rows[index]);
  }),
);
