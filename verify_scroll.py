from playwright.sync_api import sync_playwright

def verify_scroll():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Add an error listener to catch any JavaScript errors
        errors = []
        page.on("pageerror", lambda err: errors.append(err))
        page.on("console", lambda msg: errors.append(msg.text) if msg.type == "error" else None)

        page.goto('file:///app/index.html')

        # Wait for initial load
        page.wait_for_timeout(2000)

        # Get initial progress width
        initial_progress = page.evaluate("document.getElementById('scroll-progress').style.width")
        print(f"Initial progress width: {initial_progress}")

        # Scroll down
        page.evaluate("window.scrollTo(0, 1000)")
        page.wait_for_timeout(500)

        # Get new progress width
        scrolled_progress = page.evaluate("document.getElementById('scroll-progress').style.width")
        print(f"Scrolled progress width: {scrolled_progress}")

        if initial_progress == scrolled_progress:
            print("ERROR: Scroll progress did not update!")
            errors.append("Scroll progress not updated.")

        # Check for JS errors
        if errors:
            print("Found JavaScript errors/warnings:")
            for e in errors:
                print(e)
            exit(1)
        else:
            print("No JavaScript errors found and scroll progress updated successfully.")

        browser.close()

if __name__ == "__main__":
    verify_scroll()