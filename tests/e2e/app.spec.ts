import { expect, test } from '@playwright/test';

test('RoomFitの最小画面を開ける', async ({ page }) => {
  await page.goto('./');

  await expect(page).toHaveTitle('RoomFit');
  await expect(page.getByRole('heading', { name: 'RoomFit' })).toBeVisible();
  await expect(
    page.getByText('部屋と家具の寸法を、ひとつの場所で確かめられます。'),
  ).toBeVisible();
});
