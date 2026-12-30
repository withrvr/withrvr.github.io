import { defineConfig } from '@playwright/test';

export default defineConfig({
  testDir: 'tests',
  fullyParallel: true,
  forbidOnly: !!process.env.CI,
  reporter: process.env.CI ? [['github'], ['list']] : 'list',
  // Firefox runs only the tests marked @firefox: the parts where browsers have differed
  projects: [
    { name: 'chromium', use: { browserName: 'chromium' } },
    { name: 'firefox', use: { browserName: 'firefox' }, grep: /@firefox/ },
  ],
  use: { baseURL: 'http://localhost:4173', viewport: { width: 1440, height: 900 } },
  webServer: { command: 'node scripts/serve.js', env: { PORT: '4173', NEXT_PUBLIC_RESUME_URL: 'https://example.com/cv?a=1&b=2' }, url: 'http://localhost:4173', reuseExistingServer: !process.env.CI },
});
