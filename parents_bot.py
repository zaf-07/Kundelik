from playwright.sync_api import sync_playwright
from parents_login import login_password
from time import sleep
counter = 0
for login, password in login_password.items():
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=False, slow_mo=50)
        page = browser.new_page()
        page.goto("https://login.kundelik.kz/login")
        page.fill('input[data-test-id="login-field"]', login)
        page.fill('input[data-test-id="password-field"]', password)
        page.click("[data-test-id=\"login-button\"]", click_count=5)
        page.click('a[href="https://schools.kundelik.kz/children/marks.aspx"]')
        sleep(10)
        page.click('a[href="https://kundelik.kz/user/user.aspx"]')
        page.click('a[onclick="document.logout.submit();"]')
    counter += 1
    print(f'--> {counter} \n {login} --> {password} --> ✅Login Successfully!✅')

