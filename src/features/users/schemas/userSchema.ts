import { z } from "zod";
export const userSchema = z.object({
  name: z.string().trim().min(1),
  email: z.email(),
});

export const userResponseSchema = userSchema.extend({ id: z.string() });
