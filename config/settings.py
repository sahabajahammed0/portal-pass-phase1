class Settings:

    # Environment
    ENVIRONMENT = "qa"

    # Application
    BASE_URL = "https://portal-pass-admin.weavers-web.com/login"

    # Browser
    BROWSER = "chromium"
    HEADLESS = True

    # Timeouts
    DEFAULT_TIMEOUT = 30_000
    NAVIGATION_TIMEOUT = 60_000

    # Test execution
    RETRIES = 1
    WORKERS = 1

    # Evidence
    SCREENSHOT_ON_FAILURE = True
    VIDEO_ON_FAILURE = True
    TRACE_ON_FAILURE = True


settings = Settings()