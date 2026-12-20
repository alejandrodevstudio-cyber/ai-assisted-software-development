import { defineConfig } from '@playwright/test';

export default defineConfig({
  testDir: './tests/e2e',
  timeout: 30000,
  fullyParallel: false,
  workers: 1,
  reporter: [['list'], ['html', { open: 'never' }]],
  use: { baseURL: 'http://127.0.0.1:8765', browserName: 'chromium', trace: 'retain-on-failure', screenshot: 'only-on-failure' },
  webServer: {
    command: `${process.env.STUDIO_PYTHON || (process.platform === 'win32' ? 'py' : 'python3')} -m http.server 8765 --bind 127.0.0.1`,
    url: 'http://127.0.0.1:8765/demo/',
    reuseExistingServer: false,
    timeout: 20000,
  },
});
