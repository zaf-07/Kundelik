from playwright.sync_api import sync_playwright
from login_temporary_password import login_temporary_password
new_password = 'Qwerty2022'
counter = 0
for login, password in login_temporary_password.items():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=50)
        page = browser.new_page()
        page.goto("https://login.kundelik.kz/login")
        page.fill('input[data-test-id="login-field"]', login)
        page.fill('input[data-test-id="password-field"]', password)
        page.click('input[type="submit"]')
        page.fill('input[autocomplete="new-password"]', new_password)
        page.fill('input[name="RepeatedPassword"]', new_password)
        page.click('input[type="submit"]')
    counter += 1
    print(f'--> {counter} \n {login} --> {password} --> ✅Login Successfully!✅')
