import { expect, it, vi } from "vitest";
import { fireEvent, render, screen } from "@testing-library/react";
import { LoginForm } from "./LoginForm";
it("入力不足の送信を止める", async () => {
  const submit = vi.fn();
  render(<LoginForm onLogin={submit} />);
  fireEvent.click(screen.getByRole("button", { name: "ログイン" }));
  expect(await screen.findByRole("alert")).toBeTruthy();
  expect(submit).not.toHaveBeenCalled();
});
