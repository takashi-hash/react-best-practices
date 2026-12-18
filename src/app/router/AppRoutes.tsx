import { Routes, Route, Navigate } from "react-router";
import { useSession } from "../../features/auth";
import { RequireAuth } from "./guards/RequireAuth";
import { LoginPage } from "../../pages/LoginPage";
import { UsersPage } from "../../pages/UsersPage";
import { AppLayout } from "../../layouts/AppLayout";
export function AppRoutes() {
  const authenticated = useSession((state) => state.authenticated);
  return (
    <Routes>
      <Route path="/" element={<Navigate replace to="/users" />} />
      <Route
        path="/login"
        element={
          authenticated ? <Navigate replace to="/users" /> : <LoginPage />
        }
      />
      <Route element={<RequireAuth />}>
        <Route element={<AppLayout />}>
          <Route path="/users" element={<UsersPage />} />
        </Route>
      </Route>
      <Route path="*" element={<h1>ページが見つかりません</h1>} />
    </Routes>
  );
}
