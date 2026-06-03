import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";

// Proxy verso il backend FastAPI: il frontend usa percorsi relativi /api,
// che in dev vengono inoltrati a :8000 e in produzione sono serviti dallo stesso host.
export default defineConfig({
  plugins: [react()],
  server: {
    host: true, // accessibile da telefono sulla stessa rete
    port: 5173,
    proxy: {
      "/api": {
        target: "http://localhost:8000",
        changeOrigin: true,
      },
    },
  },
});
