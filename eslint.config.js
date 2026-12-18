import tseslint from "typescript-eslint";
export default tseslint.config(
  {
    ignores: [
      "node_modules/**",
      "dist/**",
      "public/**",
      "storybook-static/**",
      "src/shared/api/generated/**",
      "test-results/**",
    ],
  },
  ...tseslint.configs.recommended,
);
