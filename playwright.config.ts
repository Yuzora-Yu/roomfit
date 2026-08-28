import { defineConfig, devices } from '@playwright/test';

export default defineConfig({
  testDir: './tests/e2e',
  fullyParallel: true,
  forbidOnly: Boolean(process.env.CI),
  retries: process.env.CI ? 2 : 0,
  reporter: 'html',
  use: {
    baseURL: 'http://127.0.0.1:43901/tools/roomfit/',
    trace: 'on-first-retry',
  },
  projects: [
    {
      name: 'chromium',
      use: { ...devices['Desktop Chrome'] },
    },
  ],
  webServer: {
    command:
      'pnpm --filter @roomfit/web dev --host 127.0.0.1 --port 43901 --strictPort',
    url: 'http://127.0.0.1:43901/tools/roomfit/',
    reuseExistingServer: !process.env.CI,
  },
});
