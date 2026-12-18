import { createRoot } from "react-dom/client";
import { AppProviders } from "./app/providers/AppProviders";
import { reportWebVitals } from "./shared/observability/reportWebVitals";
import { worker } from "./app/mocks/browser";
import { restoreSession } from "./features/auth";
import { AppRoutes } from "./app/router/AppRoutes";
import "./shared/styles/app.css";
const root = createRoot(document.getElementById("root")!);
async function start() {
  await worker.start();
  await restoreSession();
  reportWebVitals();
  root.render(
    <AppProviders>
      <main>
        <AppRoutes />
      </main>
    </AppProviders>,
  );
}
start().catch(() =>
  root.render(
    <main role="alert">
      デモを起動できませんでした。ページを再読み込みしてください。
    </main>,
  ),
);
