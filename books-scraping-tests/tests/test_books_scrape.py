import pytest
from playwright.sync_api import Page


BASE_URL = "http://books.toscrape.com"


class TestHomePage:

    def test_page_title(self, page: Page):
        assert "Books to Scrape" in page.title()

    def test_books_are_displayed(self, page: Page):
        books = page.locator("article.product_pod")
        assert books.count() == 20

    def test_books_have_titles(self, page: Page):
        titles = page.locator("article.product_pod h3 a")
        for i in range(titles.count()):
            title = titles.nth(i).get_attribute("title")
            assert title and len(title) > 0, f"Книга #{i+1} не имеет названия"

    def test_books_have_prices(self, page: Page):
        prices = page.locator("article.product_pod .price_color")
        for i in range(prices.count()):
            price_text = prices.nth(i).text_content()
            assert "£" in price_text, f"Книга #{i+1} не имеет цены в фунтах"

    def test_books_have_ratings(self, page: Page):
        valid_ratings = ["One", "Two", "Three", "Four", "Five"]
        ratings = page.locator("article.product_pod p.star-rating")
        for i in range(ratings.count()):
            rating_class = ratings.nth(i).get_attribute("class")
            assert any(r in rating_class for r in valid_ratings), \
                f"Книга #{i+1} имеет некорректный рейтинг: {rating_class}"

    def test_total_books_count_displayed(self, page: Page):
        result_text = page.locator("form.form-horizontal strong").first.text_content()
        assert int(result_text) == 1000, f"Ожидалось 1000 книг, получено: {result_text}"


class TestPagination:

    def test_next_page_button_exists(self, page: Page):
        next_btn = page.locator("li.next a")
        assert next_btn.is_visible(), "Кнопка 'next' не найдена на главной странице"

    def test_navigate_to_next_page(self, page: Page):
        page.locator("li.next a").click()
        page.wait_for_load_state("networkidle")
        assert "page-2" in page.url or "catalogue/page" in page.url
        books = page.locator("article.product_pod")
        assert books.count() == 20

    def test_previous_page_button_on_page_2(self, page: Page):
        page.locator("li.next a").click()
        page.wait_for_load_state("networkidle")
        prev_btn = page.locator("li.previous a")
        assert prev_btn.is_visible(), "Кнопка 'previous' не найдена на второй странице"


class TestBookDetailPage:

    def test_open_book_detail(self, page: Page):
        page.locator("article.product_pod h3 a").first.click()
        page.wait_for_load_state("networkidle")
        assert "catalogue" in page.url

    def test_book_detail_has_title(self, page: Page):
        page.locator("article.product_pod h3 a").first.click()
        page.wait_for_load_state("networkidle")
        title = page.locator("div.product_main h1").text_content()
        assert title and len(title) > 0

    def test_book_detail_has_price(self, page: Page):
        page.locator("article.product_pod h3 a").first.click()
        page.wait_for_load_state("networkidle")
        price = page.locator("div.product_main .price_color").text_content()
        assert "£" in price

    def test_book_detail_has_stock_info(self, page: Page):
        page.locator("article.product_pod h3 a").first.click()
        page.wait_for_load_state("networkidle")
        availability = page.locator("div.product_main .availability").text_content()
        assert "In stock" in availability or "Out of stock" in availability

    def test_book_detail_has_description(self, page: Page):
        page.locator("article.product_pod h3 a").first.click()
        page.wait_for_load_state("networkidle")
        description = page.locator("#product_description ~ p")
        assert description.count() > 0

    def test_book_detail_has_product_info_table(self, page: Page):
        page.locator("article.product_pod h3 a").first.click()
        page.wait_for_load_state("networkidle")
        rows = page.locator("table.table-striped tr")
        assert rows.count() >= 5, "Таблица с характеристиками должна содержать минимум 5 строк"


class TestCategories:

    def test_categories_are_visible(self, page: Page):
        categories = page.locator("ul.nav-list > li > ul > li")
        assert categories.count() > 0, "Категории не найдены"

    def test_category_count(self, page: Page):
        categories = page.locator("ul.nav-list > li > ul > li")
        assert categories.count() == 50, f"Ожидалось 50 категорий, получено: {categories.count()}"

    def test_navigate_to_category(self, page: Page):
        page.locator("ul.nav-list > li > ul > li a").first.click()
        page.wait_for_load_state("networkidle")
        assert "category" in page.url
        books = page.locator("article.product_pod")
        assert books.count() > 0

    def test_travel_category(self, page: Page):
        page.locator("ul.nav-list > li > ul > li a", has_text="Travel").click()
        page.wait_for_load_state("networkidle")
        assert "travel" in page.url.lower()
        heading = page.locator("div.page-header h1").text_content()
        assert "Travel" in heading


class TestSearch:

    def test_scrape_all_books_on_page(self, page: Page):
        books_data = []
        books = page.locator("article.product_pod")

        for i in range(books.count()):
            book = books.nth(i)
            title = book.locator("h3 a").get_attribute("title")
            price = book.locator(".price_color").text_content().strip()
            rating = book.locator("p.star-rating").get_attribute("class").replace("star-rating ", "")
            books_data.append({"title": title, "price": price, "rating": rating})

        assert len(books_data) == 20
        for book in books_data:
            assert book["title"]
            assert "£" in book["price"]
            assert book["rating"] in ["One", "Two", "Three", "Four", "Five"]

    def test_prices_are_valid_numbers(self, page: Page):
        prices = page.locator("article.product_pod .price_color")
        for i in range(prices.count()):
            price_text = prices.nth(i).text_content().strip().replace("£", "").replace("Â", "")
            try:
                float(price_text)
            except ValueError:
                pytest.fail(f"Цена не является числом: '{price_text}'")
