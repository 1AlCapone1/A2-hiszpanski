import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import { serviceWorker } from "./scripts/sw-plugin";

// BASE_PATH is set in CI for GitHub Pages (e.g. "/A2-hiszpanski/")
export default defineConfig({
  base: process.env.BASE_PATH || "/",
  plugins: [react(), serviceWorker()],
  test: { environment: "node", include: ["src/**/*.test.ts"] },
});
