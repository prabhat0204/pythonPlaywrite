package tests

import { test, expect } from '@playwright/test';

test('testAcceptAlert', async ({ browser }) => {
    const context = await browser.newContext();
    const page = await context.newPage();
    
    try {
        await page.goto('https://example.com/alerts');

        page.on('dialog', async dialog => {
            if (dialog.type() === 'alert') {
                await dialog.accept();
            } else if (dialog.type() === 'confirm') {
                const alertText = dialog.message();
                await dialog.accept();
                expect(alertText).toBe('Expected confirmation text');
            } else if (dialog.type() === 'prompt') {
                await dialog.accept('Sample input');
            }
        });

        await page.click('button#trigger-alert');
    } catch (error) {
        console.error('Error handling alerts:', error);
    } finally {
        await page.close();
        await context.close();
    }
});