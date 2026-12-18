import { queryOptions } from "@tanstack/react-query";
import { listUsers } from "../api/usersApi";

export const usersQuery = queryOptions({
  queryKey: ["users"],
  queryFn: ({ signal }) => listUsers(signal),
});
