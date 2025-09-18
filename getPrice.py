import re
from playwright.sync_api import sync_playwright, TimeoutError as PWTimeout


_CLEAN_RE = re.compile(r"[^\d,.\u202f\u00a0]+")

def _text_to_float(text: str) -> float | None:
    """Нормализует строки вида '₴9,076.90', '9 076,90', '4.96', '4,96' → float."""
    if not text:
        return None
    s = _CLEAN_RE.sub("", text)
    s = s.replace("\u202f", "").replace("\xa0", "").replace(" ", "").strip()
    if not s:
        return None

    has_dot = "." in s
    has_comma = "," in s

    if has_dot and has_comma:
        last_dot = s.rfind(".")
        last_comma = s.rfind(",")
        dec = "." if last_dot > last_comma else ","
        thou = "," if dec == "." else "."
        s = s.replace(thou, "")
        if dec == ",":
            s = s.replace(",", ".")
    elif has_comma and not has_dot:
        parts = s.split(",")
        if len(parts) > 1 and len(parts[-1]) == 3 and sum(len(p) for p in parts[:-1]) >= 1:
            s = "".join(parts)
        else:
            s = s.replace(",", ".")
    elif has_dot and not has_comma:
        parts = s.split(".")
        if len(parts) > 1 and len(parts[-1]) == 3 and sum(len(p) for p in parts[:-1]) >= 1:
            s = "".join(parts)

    try:
        return float(s)
    except ValueError:
        return None

def get_csfloat_price(url: str, headless: bool = True, timeout_ms: int = 8000) -> float | None:
    """
    Возвращает цену из центральной карточки на csfloat.com как float.
    Примеры: '₴9,076.90' -> 9076.90, '₴4.96' -> 4.96
    """
    selectors = [
        # твой точный селектор (может меняться id диалога)
        "#mat-mdc-dialog-0 > div > div > item-detail > div.container.ng-star-inserted > div.grid-item > item-card > mat-card > div > div.footer > div.price-row.ng-star-inserted > div.price.ng-star-inserted",
        # более стабильные fallback-ы
        "item-detail item-card .footer .price-row .price",
        "item-detail .price-row .price",
    ]

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=headless)
        ctx = browser.new_context()
        page = ctx.new_page()
        page.goto(url, wait_until="networkidle")
        page.wait_for_selector("item-detail", timeout=timeout_ms)

        price_text = None
        for sel in selectors:
            try:
                price_text = page.locator(sel).first.inner_text(timeout=1500)
                if price_text:
                    break
            except PWTimeout:
                continue

        if not price_text:
            # на всякий случай снимем скрин для дебага
            page.screenshot(path="debug.png", full_page=True)
            browser.close()
            return None

        browser.close()

    return _text_to_float(price_text)


