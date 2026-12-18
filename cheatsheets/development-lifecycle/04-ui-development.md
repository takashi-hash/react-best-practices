# UI・コンポーネント開発

[ライフサイクル目次](README.md) | [全体目次](../../README.md)

## 目的

画面を独立した部品から組み立てる。

## 進め方・Best Practices

1. 既存デザインシステムと token を確認する。
2. Button・TextField などから複合 UI を構成する。
3. Storybook で正常・待機・空・エラー・無効状態を再現する。
4. 操作・キーボード・狭幅・長文・見た目を確認する。

## 成果物と配置例

- src/shared/components/ui/Button/Button.tsx
- Button.stories.tsx と Button.test.tsx（隣接）
- src/features/auth/components/LoginForm.tsx
- .storybook/ 設定

配置は設計例であり、実装済みファイルを意味しない。

## ログイン機能を題材にした例

Button + TextField + ErrorMessage → LoginForm → LoginPage。Story は props や MSW で状態を再現する。

## 完了条件

- [ ] 既存デザインシステムと token を確認することを確認した。
- [ ] Button・TextField などから複合 UI を構成することを確認した。
- [ ] Storybook で正常・待機・空・エラー・無効状態を再現することを確認した。
- [ ] 操作・キーボード・狭幅・長文・見た目を確認することを確認した。

## Anti-patterns

- 本番 API がないと UI を確認できない
- 機能固有部品を汎用化
- Story だけで E2E を代替

## 技術別チートシート

- [component-driven-development](../component-driven-development.md)
- [storybook](../storybook.md)
- [colocation](../colocation.md)
- [component-design-patterns](../component-design-patterns.md)
- [design-system](../design-system.md)
- [design-tokens](../design-tokens.md)
- [responsive-layout](../responsive-layout.md)
- [accessibility](../accessibility.md)
- [react-hook-form](../react-hook-form.md)
