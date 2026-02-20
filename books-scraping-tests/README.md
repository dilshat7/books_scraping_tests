# 📚 Books to Scrape — Web Scraping Tests

Automated web scraping tests for [books.toscrape.com](http://books.toscrape.com) — a sandbox site specifically designed for practicing web scraping.

## 🛠 Tech Stack

- **Python 3.13**
- **Playwright** — browser automation
- **pytest** — test framework
- **pytest-html** — HTML reports

## 📋 Test Coverage

| Module | Tests |
|---|---|
| `TestHomePage` | Page title, book list, titles, prices, ratings, total count |
| `TestPagination` | Next/Prev buttons, navigation between pages |
| `TestBookDetailPage` | Book detail: title, price, stock info, description, product table |
| `TestCategories` | Category visibility, count (50), navigation, Travel category |
| `TestSearch` | Full page scraping, price validation |

**Total: 21 tests**

## 🚀 Getting Started

### 1. Install dependencies

```bash
pip install -r requirements.txt
playwright install
```

### 2. Run tests

```bash
pytest tests/test_books_scrape.py -v
```

### 3. Run with HTML report

```bash
pytest tests/test_books_scrape.py -v --html=report.html
```

## 📁 Project Structure

```
books-scraping-tests/
├── conftest.py                  # Playwright fixtures
├── requirements.txt             # Dependencies
├── README.md
└── tests/
    └── test_books_scrape.py     # 21 tests
```

## ✅ Results

```
========================= 21 passed in 61.78s =========================
```
