import random
import pytest
from playwright.sync_api import expect

BASE_URL = "https://automationintesting.online/"


@pytest.fixture(scope="module")
def app_page(browser):
    context = browser.new_context()
    context.route("*/.{png,jpg,jpeg,gif,webp,svg,woff,woff2}", lambda route: route.abort())
    page = context.new_page()
    yield page
    context.close()


def test_01_homepage_and_rooms_visible(app_page):
    app_page.goto(BASE_URL, wait_until="domcontentloaded", timeout=30000)
    expect(app_page.get_by_text("Welcome to Shady Meadows B&B")).to_be_visible(timeout=10000)
    expect(app_page.get_by_role("heading", name="Our Rooms")).to_be_visible()
    expect(app_page.locator("a:has-text('Book'), button:has-text('Book')").first).to_be_visible()


def test_02_contact_form_valid_submission(app_page):
    guest_name = f"Dileep QA {random.randint(100, 999)}"
    app_page.get_by_test_id("ContactName").fill(guest_name)
    app_page.get_by_test_id("ContactEmail").fill("dileep.qa@example.com")
    app_page.get_by_test_id("ContactPhone").fill("01234567890")
    app_page.get_by_test_id("ContactSubject").fill("Automated Inquiry Check")
    app_page.get_by_test_id("ContactDescription").fill(
        "Verifying end-to-end contact form submission via Playwright automation."
    )
    app_page.get_by_role("button", name="Submit").click()
    expect(app_page.get_by_text(f"Thanks for getting in touch {guest_name}!")).to_be_visible(timeout=10000)


def test_03_contact_form_negative_validation(app_page):
    app_page.goto(BASE_URL, wait_until="domcontentloaded", timeout=30000)
    app_page.get_by_test_id("ContactName").fill("Dileep")
    app_page.get_by_test_id("ContactEmail").fill("invalid-email")
    app_page.get_by_test_id("ContactPhone").fill("123")
    app_page.get_by_test_id("ContactSubject").fill("Hi")
    app_page.get_by_test_id("ContactDescription").fill("Too short")
    app_page.get_by_role("button", name="Submit").click()
    expect(app_page.locator(".alert-danger")).to_be_visible(timeout=10000)


def test_04_guest_booking_negative_validation(app_page):
    app_page.goto(f"{BASE_URL}#booking", wait_until="domcontentloaded", timeout=30000)
    book_buttons = app_page.locator("a:has-text('Book'), button:has-text('Book')")
    book_buttons.nth(1).click()
    reserve_btn = app_page.get_by_role("button", name="Reserve Now")
    if reserve_btn.is_visible():
        reserve_btn.click()
        expect(app_page.locator(".alert-danger")).to_be_visible(timeout=10000)


def test_05_admin_login_and_inbox_verification(app_page):
    app_page.goto(f"{BASE_URL}admin", wait_until="domcontentloaded", timeout=30000)
    app_page.locator("#username").fill("admin")
    app_page.locator("#password").fill("password")
    app_page.get_by_role("button", name="Login").click()
    expect(app_page.get_by_role("link", name="Rooms")).to_be_visible(timeout=10000)
    expect(app_page.get_by_role("link", name="Report")).to_be_visible()
    expect(app_page.get_by_role("link", name="Messages")).to_be_visible()


def test_06_admin_create_room_e2e(app_page):
    room_num = str(random.randint(700, 999))
    app_page.locator("#roomName").fill(room_num)
    app_page.locator("#roomPrice").fill("140")
    app_page.locator("#wifiCheckbox").check()
    app_page.get_by_role("button", name="Create").click()
    expect(app_page.get_by_text(room_num)).to_be_visible(timeout=10000)