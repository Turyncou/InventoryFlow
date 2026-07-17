import { defineConfig, loadEnv } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig(({ mode }) => {
  const env = loadEnv(mode, ".", "");
  const backendTarget = env.INVENTORYFLOW_API_TARGET || "http://localhost:18080";

  return {
    plugins: [react()],
    server: {
      port: 5173,
      proxy: {
        "/api": backendTarget
      }
    }
  };
});
