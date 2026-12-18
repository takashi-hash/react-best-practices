import { z } from "zod";

export const sessionSchema = z.object({ authenticated: z.boolean() });
