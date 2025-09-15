package tests.utils

import { chromium } from 'playwright';
import { config } from 'dotenv';
import { createLogger, transports, format } from 'winston';

config();

const logger = createLogger({
    level: 'info',
    format: format.combine(
        format.timestamp(),
        format.json()
    ),
    transports: [
        new transports.Console(),
        new transports.File({ filename: 'test.log' })
    ]
});

export async function perform_login(page, username, password) {
    try {
        await page.goto('https://example.com/login');
        await page.fill('input[name="username"]', username);
        await page.fill('input[name="password"]', password);
        await page.click('button[type="submit"]');
        await page.waitForSelector('#welcome-message');
    } catch (error) {
        logger.error('Login failed:', error);
    }
}

export function get_config_value(key) {
    return process.env[key];
}

export function configure_logging() {
    logger.info('Logging configured');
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
    logger.error('Alert was not present when expected.');
}