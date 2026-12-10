import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

// The page calls /api/fee. In development, Vite sends it on to the fee service.
export default defineConfig({
  plugins: [react()],
  server: {
    proxy: {
      '/api': 'http://localhost:3001',
    },
  },
});
