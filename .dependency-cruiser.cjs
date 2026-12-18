module.exports = {
  forbidden: [
    ...["auth", "users"].map((feature) => ({
      name: feature + "-public-entry",
      severity: "error",
      from: { pathNot: "^src/features/" + feature + "/" },
      to: {
        path: "^src/features/" + feature + "/",
        pathNot: "^src/features/" + feature + "/index\\.ts$",
      },
    })),
    {
      name: "runtime-independent-of-tests",
      severity: "error",
      from: { path: "^src/", pathNot: "\\.test\\.tsx?$" },
      to: { path: "^tests/" },
    },
    { name: "no-cycles", severity: "error", from: {}, to: { circular: true } },
    {
      name: "shared-is-independent",
      severity: "error",
      from: { path: "^src/shared/" },
      to: { path: "^src/(app|pages|features|layouts)/" },
    },
    {
      name: "features-independent-of-routing",
      severity: "error",
      from: { path: "^src/features/" },
      to: { path: "^src/(pages|app|layouts)/" },
    },
  ],
  options: {
    doNotFollow: { path: "node_modules" },
    tsConfig: { fileName: "tsconfig.json" },
  },
};
