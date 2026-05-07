class BasePage:
    def __init__(self, page):
        self.page = page

    def navigate(self, url):
        # Using 'domcontentloaded' is faster than 'networkidle' for DemoQA
        self.page.goto(url, wait_until="domcontentloaded")

    def click(self, selector):
        element = self.page.locator(selector)
        element.scroll_into_view_if_needed()
        # force=True bypasses actionability checks if ads overlap
        element.click(force=True)

    def fill(self, selector, text):
        element = self.page.locator(selector)
        element.scroll_into_view_if_needed()
        element.fill(text)

    def get_text(self, selector):
        # Use a shorter wait to fail fast or verify visibility
        return self.page.locator(selector).inner_text(timeout=5000)
