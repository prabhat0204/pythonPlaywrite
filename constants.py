package constants

TARGET_URL = "https://example.com/login"
USERNAME_FIELD_ID = "#username"
PASSWORD_FIELD_ID = "#password"
LOGIN_BUTTON_ID = "#login"
DASHBOARD_ID = "#dashboard"
IMPLICIT_WAIT_SECONDS = 10
POST_CLICK_DELAY_MS = 500

import os

USERNAME = os.getenv("LOGIN_USERNAME")
PASSWORD = os.getenv("LOGIN_PASSWORD")