import type { Meta, StoryObj } from "@storybook/react-vite";
import { LoginForm } from "./LoginForm";
export default {
  component: LoginForm,
  args: { onLogin: async () => {} },
} satisfies Meta<typeof LoginForm>;
export const Default: StoryObj<typeof LoginForm> = {};
export const Rejected: StoryObj<typeof LoginForm> = {
  args: { error: "ログインできませんでした。" },
};
