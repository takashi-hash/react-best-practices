import { defineConfig } from "orval";
export default defineConfig({
  directory: {
    input: "contracts/openapi.json",
    output: {
      target: "src/shared/api/generated/directory.ts",
      client: "fetch",
    },
  },
});
