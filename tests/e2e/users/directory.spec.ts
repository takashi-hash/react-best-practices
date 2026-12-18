import { expect, test } from "@playwright/test";
import AxeBuilder from "@axe-core/playwright";
test("保護・認証・検索・追加・編集・ログアウト", async ({ page }) => {
  await page.goto("/users");
  await expect(page).toHaveURL(/\/login$/);
  expect(
    await page.evaluate(async () => (await fetch("/api/users")).status),
  ).toBe(401);
  await expect(page.getByRole("button", { name: "ログイン" })).toBeVisible();
  await expect(page).toHaveScreenshot("login.png");
  expect((await new AxeBuilder({ page }).analyze()).violations).toEqual([]);
  await page.getByLabel("メールアドレス").fill("demo@example.com");
  await page.getByLabel("パスワード").fill("wrong");
  await page.getByRole("button", { name: "ログイン" }).click();
  await expect(page.getByRole("alert")).toBeVisible();
  await page.getByLabel("パスワード").fill("demo1234");
  await page.getByRole("button", { name: "ログイン" }).click();
  await expect(page.getByText("山田 花子", { exact: true })).toBeVisible();
  expect((await new AxeBuilder({ page }).analyze()).violations).toEqual([]);
  await page.goto("/login");
  await expect(page).toHaveURL(/\/users$/);
  await page.getByRole("button", { name: "ユーザー追加" }).click();
  await page.getByLabel("名前", { exact: true }).fill("佐藤");
  await page.getByLabel("メールアドレス").fill("sato@example.com");
  await page.getByRole("button", { name: "保存" }).click();
  await page.getByLabel("ユーザーを検索").fill("sato");
  await expect(page.getByText("山田 花子", { exact: true })).toHaveCount(0);
  await page.getByRole("button", { name: "佐藤を編集" }).click();
  await page.getByLabel("名前", { exact: true }).fill("佐藤 太郎");
  await page.getByRole("button", { name: "保存" }).click();
  await expect(page.getByText("佐藤 太郎", { exact: true })).toBeVisible();
  await page.reload();
  await expect(page.getByText("佐藤 太郎", { exact: true })).toBeVisible();
  await page.getByRole("button", { name: "ログアウト" }).click();
  await expect(page).toHaveURL(/\/login$/);
  await page.goto("/users");
  await expect(page).toHaveURL(/\/login$/);
});

test("保存に失敗しても下書きを保ち、再送信できる", async ({ page }) => {
  await page.goto("/login");
  await page.getByLabel("メールアドレス").fill("demo@example.com");
  await page.getByLabel("パスワード").fill("demo1234");
  await page.getByRole("button", { name: "ログイン" }).click();
  await page.getByRole("button", { name: "山田 花子を編集" }).click();
  const name = page.getByLabel("名前", { exact: true });
  await name.fill("山田 春子");

  // Expire only the mock server session while the editor stays open.
  await page.evaluate(() => sessionStorage.removeItem("demo.session"));
  const save = page.getByRole("button", { name: "保存" });
  await save.click();
  await expect(page.getByRole("alert")).toHaveText("保存できませんでした。");
  await expect(name).toHaveValue("山田 春子");

  await page.evaluate(() => sessionStorage.setItem("demo.session", "yes"));
  await save.click();
  await expect(page.getByRole("button", { name: "山田 春子を編集" })).toBeVisible();
  await expect(name).toHaveCount(0);
  await expect(page.getByRole("alert")).toHaveCount(0);
});
