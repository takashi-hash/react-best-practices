import { useMutation, useQueryClient } from "@tanstack/react-query";
import { saveUser } from "../api/usersApi";
import { usersQuery } from "./usersQueries";

export function useSaveUser() {
  const client = useQueryClient();
  return useMutation({
    mutationFn: saveUser,
    onSuccess: () =>
      client.invalidateQueries({ queryKey: usersQuery.queryKey }),
  });
}
