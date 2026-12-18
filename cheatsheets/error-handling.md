# エラーハンドリング

[目次](../README.md) | 配置: `shared/api, shared/components/errors, app/router`

## Best Practices / Anti-patterns

| 推奨 | 非推奨 |
| --- | --- |
| HTTP エラーと通信失敗を区別 | fetch の非2xxを成功扱い |
| 入力エラーはフォームに表示 | 全エラーを握りつぶす |
| 描画エラーは Error Boundary | Boundary がイベントや非同期例外も捕捉すると仮定 |
| 再試行は安全な処理に限定 | 機密情報を表示 |

**理由:** 失敗の種類に応じた回復手段を提供する。

## Code Examples

以下は要点を示す抜粋。必要な import、周辺実装、設定は省略している。

```tsx
const response = await fetch(url, { signal });
if (!response.ok) throw new Error(`HTTP ${response.status}`);
const raw: unknown = await response.json();
```

## Checklist

- [ ] HTTP エラーと通信失敗を区別
- [ ] 入力エラーはフォームに表示
- [ ] 描画エラーは Error Boundary
- [ ] 再試行は安全な処理に限定

## References

- https://react.dev/reference/react/Component
- https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch

## 再送信する前に、何が確定しているかを考える

教材の401は模擬APIが保存前に返すため、下書きを保持し認証復元後に再送信できる。一方、追加要求を処理した直後に接続が切れた場合、クライアントからは保存済みか分からない。実サービスでPOSTを無条件に再送すると二重登録になり得る。再取得して照合する方法や、同じ操作を識別するキーをサーバーと合意する方法を検討する。

確認問題：名前とメールが同じ別人を許可する仕様なら、メールだけで再送済みと判定できるか。答えは「できない」。照合に使う識別子は、表示上の値と分けて設計する。
