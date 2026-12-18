# 単体・結合テスト

[目次](../README.md) | 配置: `対象ファイルの隣, tests/integration, tests/mocks`

## Best Practices / Anti-patterns

| 推奨 | 非推奨 |
| --- | --- |
| Vitest で純粋関数を検証 | 内部 state を直接検証 |
| Testing Library で利用者の操作を検証 | 全依存をモック |
| MSW で通信境界をモック | 巨大 snapshot のみ |
| テストごとに QueryClient とデータを分離 | テスト順序への依存 |

**理由:** 振る舞いを検証し、実装変更に耐えるテストにする。

## Code Examples

以下は要点を示す抜粋。必要な import、周辺実装、設定は省略している。

```tsx
render(<LoginForm />);
await userEvent.setup().click(screen.getByRole('button', { name: 'ログイン' }));
expect(await screen.findByText('メールは必須です')).toBeVisible();
```

## ログイン画面のテストで何を探すか

[LoginForm.test.tsx](../src/features/auth/components/LoginForm.test.tsx) は「ログイン」という名前の button を探して押し、alert が現れるのを待ってから、送信されなかったことを確認します。CSS クラスが変わってもこの手順は同じです。名前付きボタンは getByRole、ラベル付き入力は getByLabelText、操作後に現れる通知は findByRole と、利用者が識別できる特徴と表示タイミングに合わせて選びます。[Testing Library：クエリの選び方](https://testing-library.com/docs/queries/about/)

## Checklist

- [ ] Vitest で純粋関数を検証
- [ ] Testing Library で利用者の操作を検証
- [ ] MSW で通信境界をモック
- [ ] テストごとに QueryClient とデータを分離

## References

- https://vitest.dev/guide/
- https://testing-library.com/docs/guiding-principles/
- https://mswjs.io/docs/
