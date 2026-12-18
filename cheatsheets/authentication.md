# ログイン・ページ保護

[目次](../README.md) | 配置: `features/auth, app/router/guards`

## Best Practices / Anti-patterns

| 推奨 | 非推奨 |
| --- | --- |
| セッション確認中・未認証・認証済・通信失敗を区別 | localStorage の boolean を認証根拠にする |
| 同一オリジン BFF では HttpOnly Secure Cookie を検討 | ガードを唯一の認可にする |
| 401 と 403 を区別 | 外部 URL への無検証リダイレクト |
| ログアウト時にサーバー失効と個人キャッシュ消去 | 通信失敗を未認証扱い |

**理由:** 画面保護は UX。サーバーが各リクエストの認可を強制する。

## Code Examples

工程4で認証の結果を共有するストアを作り、工程6で [main.tsx](../src/main.tsx) が MSW の起動 → セッション復元 → 性能計測の登録 → 描画の順に実行する。未ログイン時の GET /api/session は 200 と `{ authenticated: false }` を返す。復元自体に失敗したら起動エラーを表示する。

[RequireAuth.tsx](../src/app/router/guards/RequireAuth.tsx) は復元済みの値を読み、認証済みなら子ルート、未認証ならログイン画面を選ぶ。

```tsx
import { Navigate, Outlet } from "react-router";
import { useSession } from "../../../features/auth";

export function RequireAuth() {
  const authenticated = useSession((state) => state.authenticated);
  return authenticated ? <Outlet /> : <Navigate replace to="/login" />;
}
```

試す順番は、未ログインで /users を開く → /login に移る → ログイン後に再読み込み → 名簿が残る → ログアウトして /users を再度開く。保存時の401は別の失敗で、フォームを開いたまま再送信できる。実サービスの認可はサーバーでも行う。

## Checklist

- [ ] セッション確認中・未認証・認証済・通信失敗を区別
- [ ] 同一オリジン BFF では HttpOnly Secure Cookie を検討
- [ ] 401 と 403 を区別
- [ ] ログアウト時にサーバー失効と個人キャッシュ消去

## References

- https://cheatsheetseries.owasp.org/cheatsheets/Session_Management_Cheat_Sheet.html
- https://reactrouter.com/start/data/routing
