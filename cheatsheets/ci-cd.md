# CI/CD・品質

[目次](../README.md) | 配置: `.github/workflows, package.json`

## Best Practices / Anti-patterns

| 推奨 | 非推奨 |
| --- | --- |
| lockfile をコミットし再現可能な install | CI で依存を無制限更新 |
| 型検査・Lint・単体・E2E・build を実行 | 失敗を continue-on-error で隠す |
| 最小権限と secrets 管理 | 本番認証情報をテストに使用 |
| 失敗時に trace を保存 | 認証 storageState を artifact に無検討保存 |

**理由:** 再現性と変更時の品質ゲートを確保する。

## Code Examples

以下は要点を示す抜粋。必要な import、周辺実装、設定は省略している。

```bash
npm ci
npx tsc --noEmit
npm run lint
npx vitest run
npx playwright install --with-deps chromium
npx playwright test --project=chromium
npm run build
```

## Checklist

- [ ] lockfile をコミットし再現可能な install
- [ ] 型検査・Lint・単体・E2E・build を実行
- [ ] 最小権限と secrets 管理
- [ ] 失敗時に trace を保存

## References

- https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions
- https://playwright.dev/docs/ci
