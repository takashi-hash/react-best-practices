import { expect, test } from "@playwright/test";

test.beforeEach(async ({ page }) => {
  await page.goto("/login");
  await page.getByLabel("メールアドレス").fill("demo@example.com");
  await page.getByLabel("パスワード").fill("demo1234");
  await page.getByRole("button", { name: "ログイン" }).click();
  await expect(page.getByRole("heading", { name: "ユーザー一覧" })).toBeVisible();
});

test("編集中の人と切り替え先を区別し、続けるか破棄するかを選べる", async ({ page }) => {
  const name = page.getByLabel("名前", { exact: true });
  const email = page.getByLabel("メールアドレス");
  const yamada = page.getByRole("button", { name: "山田 花子を編集" });
  const sato = page.getByRole("button", { name: "佐藤を編集" });
  const dialog = page.getByRole("dialog", { name: "下書きを破棄しますか？" });

  await page.getByRole("button", { name: "ユーザー追加" }).click();
  await name.fill("佐藤");
  await email.fill("sato@example.com");
  await page.getByRole("button", { name: "保存" }).click();
  await sato.waitFor();
  await yamada.click();
  await name.fill("山田 春子");
  await yamada.click();
  await expect(dialog).toHaveCount(0);
  await expect(name).toHaveValue("山田 春子");

  await sato.click();
  await expect(dialog).toContainText("佐藤の編集");
  await expect(dialog.getByRole("button", { name: "編集を続ける" })).toBeFocused();
  await dialog.getByRole("button", { name: "編集を続ける" }).click();
  await expect(name).toHaveValue("山田 春子");
  await expect(email).toHaveValue("hanako@example.com");

  const search = page.getByRole("searchbox");
  await search.fill("sato");
  await sato.click();
  await dialog.getByRole("button", { name: "破棄して切り替える" }).click();
  await expect(name).toHaveValue("佐藤");
  await expect(email).toHaveValue("sato@example.com");
  await expect(search).toHaveValue("sato");
  await search.fill("");
  await yamada.click();
  await expect(dialog).toHaveCount(0);
  await expect(name).toHaveValue("山田 花子");
});

test("元に戻した入力はすぐ切り替え、新規の下書きも保護する", async ({ page }) => {
  const add = page.getByRole("button", { name: "ユーザー追加" });
  const yamada = page.getByRole("button", { name: "山田 花子を編集" });
  const name = page.getByLabel("名前", { exact: true });
  const email = page.getByLabel("メールアドレス");
  const dialog = page.getByRole("dialog");

  await yamada.click();
  await email.fill("other@example.com");
  await add.click();
  await expect(dialog).toContainText("新しいユーザーの追加");
  await page.keyboard.press("Escape");
  await expect(email).toHaveValue("other@example.com");
  await email.fill("hanako@example.com");
  await add.click();
  await expect(dialog).toHaveCount(0);
  await expect(name).toHaveValue("");

  await name.fill("田中");
  await yamada.click();
  await dialog.getByRole("button", { name: "編集を続ける" }).click();
  await expect(name).toHaveValue("田中");
  await yamada.click();
  await dialog.getByRole("button", { name: "破棄して切り替える" }).click();
  await expect(name).toHaveValue("山田 花子");
  await expect(page.getByRole("button", { name: "田中を編集" })).toHaveCount(0);
});
