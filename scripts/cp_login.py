import time
import json
from playwright.sync_api import sync_playwright

SCREENSHOTS_DIR = "C:/Xanadu_requirement_project/screenshots/cp-portal"

def take_screenshot(page, name, full_page=True):
    path = f"{SCREENSHOTS_DIR}/{name}.png"
    page.screenshot(path=path, full_page=full_page)
    print(f"Screenshot saved: {path}")
    return path

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=["--no-sandbox"])
        context = browser.new_context(
            viewport={"width": 1440, "height": 900},
            device_scale_factor=1
        )
        page = context.new_page()

        # Enable request logging to capture API calls
        api_calls = []
        def handle_response(response):
            url = response.url
            if "/api/" in url or "/graphql" in url:
                api_calls.append({
                    "url": url,
                    "status": response.status,
                    "method": response.request.method
                })
        page.on("response", handle_response)

        # Step 1: Navigate to login page
        print("=== Step 1: Navigate to login page ===")
        page.goto("https://uat-web.xrportal.in/login", wait_until="networkidle", timeout=30000)
        time.sleep(2)
        take_screenshot(page, "cp-login-page")

        print("\nPage title:", page.title())
        print("Page URL:", page.url)

        # Check for form elements
        print("\n=== Form elements ===")
        inputs = page.query_selector_all("input")
        for inp in inputs:
            print(f"  Input: type={inp.get_attribute('type')}, placeholder={inp.get_attribute('placeholder')}, name={inp.get_attribute('name')}, id={inp.get_attribute('id')}")

        buttons = page.query_selector_all("button")
        for btn in buttons:
            print(f"  Button: text='{btn.inner_text().strip()}', type={btn.get_attribute('type')}")

        # Step 2: Enter phone number
        print("\n=== Step 2: Enter phone number ===")
        phone_input = page.query_selector("input[type='tel'], input[type='number'], input[placeholder*='phone' i], input[placeholder*='mobile' i], input[placeholder*='number' i]")
        if not phone_input:
            phone_input = page.query_selector("input:visible")

        if phone_input:
            phone_input.click()
            phone_input.fill("9820622438")
            print("Phone number entered: 9820622438")
            take_screenshot(page, "cp-phone-entered")

            time.sleep(1)
            send_otp_btn = None
            for btn in page.query_selector_all("button"):
                text = btn.inner_text().strip().lower()
                if any(keyword in text for keyword in ["otp", "send", "continue", "next", "submit", "proceed", "get", "login"]):
                    send_otp_btn = btn
                    print(f"Found OTP button: '{btn.inner_text().strip()}'")
                    break

            if send_otp_btn:
                send_otp_btn.click()
                print("Clicked OTP button")
                time.sleep(3)
                take_screenshot(page, "cp-otp-screen")

                print(f"\nURL after OTP request: {page.url}")
                otp_inputs = page.query_selector_all("input")
                for inp in otp_inputs:
                    print(f"  Input: type={inp.get_attribute('type')}, placeholder={inp.get_attribute('placeholder')}, maxlength={inp.get_attribute('maxlength')}")

                # Step 3: Enter OTP
                print("\n=== Step 3: Enter OTP ===")
                otp_fields = page.query_selector_all("input[type='tel'], input[type='number'], input[type='text']")
                otp_fields = [f for f in otp_fields if f.is_visible()]
                print(f"Found {len(otp_fields)} visible input fields")

                if len(otp_fields) >= 6:
                    otp = "147258"
                    for i, digit in enumerate(otp):
                        if i < len(otp_fields):
                            otp_fields[i].fill(digit)
                    print("OTP entered digit by digit (6 fields)")
                elif len(otp_fields) >= 1:
                    for field in otp_fields:
                        maxlen = field.get_attribute("maxlength")
                        placeholder = field.get_attribute("placeholder") or ""
                        if maxlen and int(maxlen) >= 4:
                            field.fill("147258")
                            print(f"OTP entered in single field (maxlength={maxlen})")
                            break
                        elif "otp" in placeholder.lower() or "code" in placeholder.lower():
                            field.fill("147258")
                            print("OTP entered in field with OTP placeholder")
                            break
                    else:
                        otp_fields[0].fill("147258")
                        print("OTP entered in first available field")

                time.sleep(1)
                take_screenshot(page, "cp-otp-entered")

                # Look for verify/submit button
                verify_btn = None
                for btn in page.query_selector_all("button"):
                    text = btn.inner_text().strip().lower()
                    if any(keyword in text for keyword in ["verify", "login", "submit", "continue", "proceed"]):
                        verify_btn = btn
                        print(f"Found verify button: '{btn.inner_text().strip()}'")
                        break

                if verify_btn:
                    verify_btn.click()
                    print("Clicked verify button")
                    time.sleep(5)
                    take_screenshot(page, "cp-after-login")

                    print(f"\n=== After login ===")
                    print(f"URL: {page.url}")
                    print(f"Title: {page.title()}")

                    body_text = page.inner_text("body")
                    print(f"\n=== Page body text (first 3000 chars) ===")
                    print(body_text[:3000])

                    # Check for navigation elements
                    print("\n=== Navigation elements ===")
                    nav_items = page.query_selector_all("nav a, nav button, [class*='nav'] a, [class*='sidebar'] a, [class*='menu'] a, aside a")
                    for item in nav_items:
                        href = item.get_attribute("href") or ""
                        text = item.inner_text().strip()
                        if text:
                            print(f"  Nav: text='{text}', href='{href}'")

                    # All links
                    print("\n=== All links on page ===")
                    all_links = page.query_selector_all("a")
                    for link in all_links:
                        href = link.get_attribute("href") or ""
                        text = link.inner_text().strip()
                        if text and len(text) < 100:
                            print(f"  Link: text='{text}', href='{href}'")
                else:
                    print("Could not find verify button")
            else:
                print("Could not find send OTP button")
        else:
            print("Could not find phone input field")

        # Print API calls captured
        print(f"\n=== API calls captured ({len(api_calls)}) ===")
        for call in api_calls[:30]:
            print(f"  {call['method']} {call['url']} -> {call['status']}")

        browser.close()

if __name__ == "__main__":
    main()
