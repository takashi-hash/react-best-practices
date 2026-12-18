# セキュリティ

[目次](../README.md) | 配置: `shared/api, app/config, backend`

## Best Practices / Anti-patterns

| 推奨 | 非推奨 |
| --- | --- |
| サーバーでリソース単位の認可 | VITE_ 環境変数に秘密鍵 |
| Cookie 認証は CSRF 対策を併用 | 未検証 HTML の dangerouslySetInnerHTML |
| 外部 HTML は必要時のみ適切に sanitize | CORS を認可と誤認 |
| CSP と依存監査を多層防御に | 機密情報をログへ出す |

**理由:** ブラウザのコードと設定は利用者から見える。

## Code Examples

以下は要点を示す抜粋。必要な import、周辺実装、設定は省略している。

```tsx
// NG: <div dangerouslySetInnerHTML={{ __html: untrusted }} />
// OK: テキストとして表示
return <div>{untrusted}</div>;
```

## Checklist

- [ ] サーバーでリソース単位の認可
- [ ] Cookie 認証は CSRF 対策を併用
- [ ] 外部 HTML は必要時のみ適切に sanitize
- [ ] CSP と依存監査を多層防御に

## References

- https://cheatsheetseries.owasp.org/
- https://vite.dev/guide/env-and-mode
