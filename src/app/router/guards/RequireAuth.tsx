import { Navigate, Outlet } from "react-router";
import { useSession } from "../../../features/auth";

export function RequireAuth() {
  const authenticated = useSession((state) => state.authenticated);
  return authenticated ? <Outlet /> : <Navigate replace to="/login" />;
}
