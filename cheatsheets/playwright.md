# Playwright E2E

[目次](../README.md) | 配置: `tests/e2e, playwright.config.ts`

## Best Practices / Anti-patterns

| 推奨 | 非推奨 |
| --- | --- |
| getByRole/getByLabel を優先 | waitForTimeout で固定待機 |
| web-first assertion を await | CSS 階層に依存する locator |
| 各テストを独立 | テスト間で状態を引き継ぐ |
| 認証 storageState は gitignore、更新系はアカウント分離 | モック E2E だけで実 API 認可を保証 |

**理由:** 自動待機と独立性で flaky test を減らす。

## Code Examples

以下は要点を示す抜粋。必要な import、周辺実装、設定は省略している。

```tsx
test('未認証ではログインへ遷移', async ({ page }) => {
  await page.goto('/users');
  await expect(page).toHaveURL(/\/login(?:\?|$)/);
  await expect(page.getByRole('button', { name: 'ログイン' })).toBeVisible();
});
```

## Checklist

- [ ] getByRole/getByLabel を優先
- [ ] web-first assertion を await
- [ ] 各テストを独立
- [ ] 認証 storageState は gitignore、更新系はアカウント分離

## References

- https://playwright.dev/docs/best-practices
- https://playwright.dev/docs/auth
