package tests.utils

import { chromium } from 'playwright';
import { expect } from 'chai';

export async function login(page, username, password) {
    try {
        await page.goto('https://example.com/login');
        await page.fill('input[name="username"]', username);
        await page.fill('input[name="password"]', password);
        await page.click('button[type="submit"]');
        await page.waitForSelector('#welcome-message');
    } catch (error) {
        console.error('Login failed:', error);
    }
}

export async function is_alert_present(page) {
    let alertPresent = false;
    try {
        await page.waitForEvent('dialog', { timeout: 5000 });
        alertPresent = true;
    } catch (error) {
        alertPresent = false;
    }
    return alertPresent;
}

export function handle_alert_not_present() {
    console.error('Alert was not present when expected.');
}