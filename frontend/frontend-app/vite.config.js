import path, { dirname } from "path"
import { fileURLToPath } from "url"
import { defineConfig } from "vite"
import react from "@vitejs/plugin-react"

const __filename = fileURLToPath(import.meta.url)
const __dirname = dirname(__filename)

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [react()],
  define: {
    "process.env": {},
  },
  resolve: {
    alias: {
      crypto: "crypto-browserify",
      stream: "stream-browserify",
      assert: "assert",
      util: "util",
      "@": path.resolve(__dirname, "./src"),
    },
  },
  optimizeDeps: {
    include: ["crypto-browserify", "stream-browserify", "assert", "util"],
  },
  server: {
    host: true,
    port: 5173,
  },
})
