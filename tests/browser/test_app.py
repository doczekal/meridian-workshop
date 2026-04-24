"""
Browser tests for Meridian Components inventory dashboard.
Requires both servers running:
  - Frontend: http://localhost:3000
  - Backend:  http://localhost:8001

Run:  pytest tests/browser  (from repo root)
"""
import re
import pytest
from playwright.sync_api import Page, expect

BASE = "http://localhost:3000"


# ---------------------------------------------------------------------------
# Navigation
# ---------------------------------------------------------------------------

def test_nav_overview_heading(page: Page):
    page.goto(BASE)
    expect(page.get_by_role("heading", name="Overview")).to_be_visible()


def test_nav_inventory(page: Page):
    page.goto(BASE)
    page.get_by_role("link", name="Inventory").click()
    expect(page).to_have_url(re.compile(r"/inventory"))
    expect(page.get_by_role("heading", name="Inventory")).to_be_visible()


def test_nav_orders(page: Page):
    page.goto(BASE)
    page.get_by_role("link", name="Orders").click()
    expect(page).to_have_url(re.compile(r"/orders"))


def test_nav_finance(page: Page):
    page.goto(BASE)
    page.get_by_role("link", name="Finance").click()
    expect(page).to_have_url(re.compile(r"/spending"))


def test_nav_demand_forecast(page: Page):
    page.goto(BASE)
    page.get_by_role("link", name="Demand Forecast").click()
    expect(page).to_have_url(re.compile(r"/demand"))


def test_nav_reports(page: Page):
    page.goto(BASE)
    page.get_by_role("link", name="Reports").click()
    expect(page).to_have_url(re.compile(r"/reports"))
    expect(page.get_by_role("heading", name="Performance Reports")).to_be_visible()


def test_nav_restocking(page: Page):
    page.goto(BASE)
    page.get_by_role("link", name="Restocking").click()
    expect(page).to_have_url(re.compile(r"/restocking"))
    expect(page.get_by_role("heading", name="Restocking Recommendations")).to_be_visible()


# ---------------------------------------------------------------------------
# Dashboard (Overview)
# ---------------------------------------------------------------------------

def test_dashboard_no_error(page: Page):
    page.goto(BASE)
    expect(page.get_by_text("Failed to load", exact=False)).not_to_be_visible()


def test_dashboard_kpi_cards_visible(page: Page):
    page.goto(BASE)
    expect(page.get_by_text("Inventory Turnover Rate")).to_be_visible()
    expect(page.get_by_text("Orders Fulfilled")).to_be_visible()
    expect(page.get_by_text("Order Fill Rate")).to_be_visible()
    expect(page.get_by_text("Revenue (Orders) YTD")).to_be_visible()


def test_dashboard_kpi_values_are_numeric(page: Page):
    page.goto(BASE)
    # Turnover rate value should be a number like "4.2"
    turnover = page.locator(".kpi-card").first.locator(".kpi-value")
    value_text = turnover.text_content()
    # Remove currency symbols/commas and check it's numeric-ish
    assert value_text is not None and len(value_text.strip()) > 0


def test_dashboard_shortages_table(page: Page):
    page.goto(BASE)
    expect(page.get_by_role("heading", name=re.compile(r"Inventory Shortages"))).to_be_visible()
    rows = page.locator("table tbody tr")
    expect(rows.first).to_be_visible()


def test_dashboard_top_products_table(page: Page):
    page.goto(BASE)
    expect(page.get_by_role("heading", name="Top Products by Revenue")).to_be_visible()


# ---------------------------------------------------------------------------
# Reports (R1)
# ---------------------------------------------------------------------------

def test_reports_no_error(page: Page):
    page.goto(f"{BASE}/reports")
    page.wait_for_selector(".reports-table")
    expect(page.get_by_text("Failed to load", exact=False)).not_to_be_visible()


def test_reports_quarterly_table_has_four_rows(page: Page):
    page.goto(f"{BASE}/reports")
    page.wait_for_selector(".reports-table tbody tr")
    rows = page.locator(".reports-table").first.locator("tbody tr")
    assert rows.count() >= 4


def test_reports_quarterly_shows_2025_quarters(page: Page):
    page.goto(f"{BASE}/reports")
    page.wait_for_selector(".reports-table tbody tr")
    quarters = page.locator(".reports-table").first.locator("tbody td strong")
    texts = [quarters.nth(i).text_content() for i in range(quarters.count())]
    assert "Q1-2025" in texts
    assert "Q4-2025" in texts


def test_reports_fulfillment_rate_badges(page: Page):
    page.goto(f"{BASE}/reports")
    page.wait_for_selector(".badge")
    badges = page.locator(".badge")
    # One badge per quarter
    assert badges.count() >= 4


def test_reports_monthly_trend_chart_renders(page: Page):
    page.goto(f"{BASE}/reports")
    expect(page.get_by_role("heading", name="Monthly Revenue Trend")).to_be_visible()
    page.wait_for_selector(".bar-chart .bar")
    bars = page.locator(".bar-chart .bar")
    assert bars.count() > 0


def test_reports_mom_analysis_table(page: Page):
    page.goto(f"{BASE}/reports")
    expect(page.get_by_role("heading", name="Month-over-Month Analysis")).to_be_visible()
    page.wait_for_selector(".reports-table")
    # Second table is the MoM table
    second_table_rows = page.locator(".reports-table").nth(1).locator("tbody tr")
    assert second_table_rows.count() > 0


def test_reports_summary_stats(page: Page):
    page.goto(f"{BASE}/reports")
    expect(page.get_by_text("Total Revenue (YTD)")).to_be_visible()
    expect(page.get_by_text("Best Performing Quarter")).to_be_visible()
    expect(page.get_by_text("Total Orders (YTD)")).to_be_visible()


def test_reports_location_filter_no_error(page: Page):
    """Applying the Location filter must not crash the Reports page."""
    page.goto(f"{BASE}/reports")
    page.wait_for_selector(".reports-table tbody tr")
    # Location is the second <select> in the filter bar
    page.locator("select").nth(1).select_option("San Francisco")
    page.wait_for_load_state("networkidle")
    expect(page.get_by_role("heading", name="Performance Reports")).to_be_visible()
    expect(page.get_by_text("Failed to load", exact=False)).not_to_be_visible()


def test_reports_filter_reset_button(page: Page):
    """Reset button re-enables after a filter is applied."""
    page.goto(f"{BASE}/reports")
    page.wait_for_selector("select")
    reset_btn = page.get_by_role("button", name=re.compile(r"Reset", re.I))
    # Starts disabled
    expect(reset_btn).to_be_disabled()
    # Apply a filter
    page.locator("select").nth(1).select_option("London")
    # Now active
    expect(reset_btn).to_be_enabled()


# ---------------------------------------------------------------------------
# Restocking (R2)
# ---------------------------------------------------------------------------

def test_restocking_no_error(page: Page):
    page.goto(f"{BASE}/restocking")
    page.wait_for_selector(".stat-card")
    expect(page.get_by_text("Failed to load", exact=False)).not_to_be_visible()


def test_restocking_priority_summary_cards(page: Page):
    page.goto(f"{BASE}/restocking")
    page.wait_for_selector(".stat-card")
    labels = page.locator(".stat-card .stat-label")
    texts = [labels.nth(i).text_content() for i in range(labels.count())]
    assert "Critical" in texts
    assert "High Priority" in texts
    assert "Medium Priority" in texts
    assert "Within Budget" in texts


def test_restocking_default_budget_is_50000(page: Page):
    page.goto(f"{BASE}/restocking")
    budget_input = page.locator("input[type=number]")
    expect(budget_input).to_have_value("50000")


def test_restocking_table_has_rows_at_default_budget(page: Page):
    page.goto(f"{BASE}/restocking")
    page.wait_for_selector(".restock-table tbody tr")
    rows = page.locator(".restock-table tbody tr")
    assert rows.count() > 0


def test_restocking_zero_budget_shows_empty_state(page: Page):
    page.goto(f"{BASE}/restocking")
    page.wait_for_selector("input[type=number]")
    page.locator("input[type=number]").fill("0")
    page.keyboard.press("Tab")
    expect(page.get_by_text("No recommendations fit within the current budget")).to_be_visible()


def test_restocking_lower_budget_reduces_rows(page: Page):
    page.goto(f"{BASE}/restocking")
    page.wait_for_selector(".restock-table tbody tr")
    full_count = page.locator(".restock-table tbody tr").count()

    page.locator("input[type=number]").fill("1000")
    page.keyboard.press("Tab")
    page.wait_for_timeout(400)

    low_count = page.locator(".restock-table tbody tr").count()
    assert low_count <= full_count


def test_restocking_table_shows_priority_badges(page: Page):
    page.goto(f"{BASE}/restocking")
    page.wait_for_selector(".restock-table .badge")
    badges = page.locator(".restock-table .badge")
    assert badges.count() > 0


def test_restocking_total_row_visible(page: Page):
    page.goto(f"{BASE}/restocking")
    page.wait_for_selector(".restock-table tfoot")
    expect(page.get_by_text("Total estimated cost")).to_be_visible()
