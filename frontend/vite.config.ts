import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

export default defineConfig({
  plugins: [react()],
  server: {
    port: 3000,
    proxy: {
      "/upload":         { target: "http://localhost:8111", changeOrigin: true },
      "/stream":         { target: "http://localhost:8111", changeOrigin: true },
      "/privacy_policy": { target: "http://localhost:8111", changeOrigin: true },
    },
  },
  build: {
    outDir: "../frontend_dist",
    emptyOutDir: true,
  },
});
