"""
Anti-Fragile Stock & Startup Screener (Streamlit)
=================================================
Run locally:  streamlit run app.py
Deploy:       put app.py and requirements.txt in the root of a GitHub repo, then point
              Streamlit Community Cloud at app.py.

Two lenses
  1. Public Equity Screen - 15 independent pillars for profitable listed companies (US and India).
  2. Venture Lens         - 6 pillars plus a cash-runway / breakeven model for pre-profit companies.

Version 2 adds an optional macro overlay. Every part of it is OFF by default, so out of the box the
scores, labels, gates and forward valuation are exactly those of version 1:
  * Rate links     - tie the required return to the 10-year yield, and the exit-multiple floor to rates.
  * Stress tests   - information only: interest cover if rates rise, debt due within a year, earnings
                     cyclicality, gross-margin pricing power, and a regulation flag that you set yourself.
  * Macro backdrop - US and India market readings (rates, inflation, volatility, trend), side by side.
Nothing macro-related changes a pillar weight or a pillar score.

Version 2.1 adds one more optional tab, also OFF by default and also information only:
  * Sector & market context - the stock's sector against the market, trend health, how the sector held
                     up in past sell-offs, an all-sector leaderboard, headlines, ownership figures and a
                     checklist for your own research on a catalyst. It never touches a score or a label.

Version 2.2 adds two more sections inside that tab, with the same rules (off by default, information only):
  * Capital allocation - asset growth, capital spending against depreciation, cash paid for acquisitions,
                     goodwill, debt and share-count changes, worked out from the annual statements the app
                     has already loaded (no extra fetching).
  * Company filings - a US company's recent SEC 8-K reports with their item codes (agreements, completed
                     acquisitions, equity sales, officer changes and so on). It needs a contact email, which
                     the SEC asks every automated request to carry; nothing is fetched without one.

Version 2.3 lets you type a company name as well as a ticker symbol:
  * Company search - Yahoo Finance's own search turns the text into listed companies (US and India). A
                     ticker that is clear runs exactly as before. A name that could mean several companies
                     shows a pick-one list first, so the wrong company is never analysed silently. If the
                     search cannot be reached, the typed text is used as a ticker, as in version 2.2.
                     Finding a company never changes a score, a label or a gate.

Version 2.4 is a layout change for phones. The scoring is untouched:
  * Controls on the page - the mode switch, the search box and the Run button sit at the top of the page (no
                     sidebar drawer to open), and the Go key on the phone keyboard runs the search. The many
                     optional settings are in one folded Settings panel.
  * Verdict first  - each result opens on a card with the company, the rating, and a gauge of the score against
                     the Weak, Mixed and Strong bands. The 15 pillars are compact rows you can tap for detail.
  * Phone-sized    - two-up number tiles, charts that do not trap your finger while you scroll, larger tap
                     targets and no dependence on hovering.

Version 2.4.1 keeps the app working when Yahoo's quote service refuses a shared cloud server. The scoring is untouched:
  * Reduced-data mode - if Yahoo's quote service answers a valid symbol with almost nothing (a known pattern on
                     shared hosts), the price comes from the daily price history, the name and sector from Yahoo's
                     search service, and the valuation inputs from the annual statements. The result says so on
                     screen. Nothing is rebuilt that cannot be sourced, and the next run asks the quote service again.
  * Honest errors  - a refused quote is no longer reported as a wrong symbol, and the Technical details box says
                     what Yahoo did answer.
  * Layout         - the mode buttons fill the width (Pre-profit was cut off), and the page ends with some space so
                     that the Streamlit badge does not cover the last line.

Version 2.5 puts the valuation sliders next to the numbers they change. The scoring and the model are untouched:
  * Live scenario panel - the six valuation sliders moved from Settings into the Valuation tab of the result. Three
                     numbers (entry price, fair value, implied return) sit above them and change as soon as a
                     slider is released, with no second tap on Run audit. They show what each number was at the
                     default settings, and a grey note says when a slider cannot move this particular stock.

Version 2.6 adds a Filing notes strip at the top of a US result. Display only: no score, label, gate or valuation changes:
  * Filing notes   - from the company's own SEC 8-K filings: restatement notices (item 4.02), auditor changes (4.01),
                     impairments (2.06), listing notices (3.01), bankruptcy (1.03) and debt triggers (2.04) filed in the
                     last year, and officer or director changes (5.02) and new financial obligations (2.03) that are
                     recent. It needs the same SEC contact email as the filings list, but not the Context tab. It lists
                     what was filed and does not say whether an event is good or bad. It does not read the commitments
                     and guarantees that sit in the notes of a 10-K or 10-Q.

Version 2.6.1 only moves the box for that contact email: it was the last box of the Context tab inside Settings, which was
easy to miss on a phone, and is now the first thing inside Settings. Nothing else changes.

Version 2.7 adds three views to the Valuation tab. Display only: no score, label, gate or entry price changes, and nothing new is fetched:
  * What the price needs - the yearly growth at which the model's fair value would equal today's price, in the pinned strip next to
                     the growth the model used, and in a sentence under the sliders. The growth cap does not apply to it.
  * Bear, base and bull - three tiles: the growth the model used times 0.5, 1 and 1.5, and its exit P/E times 0.8, 1 and 1.2.
  * Long-horizon what-if - a growth path of your own over 3, 5, 7 or 10 years and an exit P/E, with the fair value, the return a year
                     and the growth in year 1 that today's price would need. It sits in a folded section.

Version 2.7.1 fixes a blank Valuation tab. The valuation starts from Yahoo's trailing EPS, and when that one field was missing for
a company that earns money (it happened for Nvidia) there was nothing to start from. Now, only when it is missing, the EPS is taken
from Yahoo's second EPS field, or worked out from the price and Yahoo's trailing P/E, or from trailing net income and the share
count, or taken as the latest annual EPS, in that order, and the Valuation tab says which. A figure Yahoo did send is never replaced.
When no valuation can be made the tab now lists the price, EPS, P/E and net income the app did receive. The model, the scores, the
labels, the gates and the entry price work exactly as before.

Version 2.7.2 makes the pinned strip of the Valuation tab readable and the text in its boxes larger. The strip took its background from
the phone's dark-mode setting but its text colour from the app's own theme, and this app is drawn light whatever the phone says, so a
phone in dark mode gave a dark box with dark text. The strip now carries its own background and text colour as a pair, chosen from the
theme Streamlit reports for the page (st.context.theme.type, in newer Streamlit versions) and light when it does not say. The labels,
numbers and notes in the tiles, the bear/base/bull tiles and the grey notes under the sliders are larger. Display only: no number,
score, label, gate or entry price changes.

Version 2.8 adds a look-back to the Valuation tab. Display only: no number in the model, no score, label, gate or entry price changes:
  * Look-back      - in a folded panel under the bear/base/bull tiles, one company's own track record. For each of the last few fiscal
                     year-ends (Yahoo's annual statements hold about four years) it takes that day's closing price and that year's EPS, shows
                     the P/E then and the P/E of the same price on the EPS that came one and two years later, and sets the growth the model
                     would have needed at that price, with your current settings, beside the growth the EPS delivered. It is hindsight on
                     one company, not a forecast. It asks Yahoo for the daily price history only when the box in its panel is ticked. Old
                     per-share figures are put on today's share count by judging, from net income and EPS, which count Yahoo's figure is on;
                     where that cannot be told (or the share count, price or EPS is missing) the year says it can't be checked.

Version 2.8.1 fixes the look-back for a company whose annual EPS Yahoo does not send: it said "no annual earnings per share" for Nvidia,
whose EPS Yahoo had also left out of its quote (the 2.7.1 case). When Yahoo sent fewer than two years of annual EPS, the look-back now
works EPS out as net income (the income statement's, else the cash-flow statement's) over today's share count, which is on today's count
by construction, so a stock split cannot throw it off, and says so on the panel. It ignores buybacks and new shares since, so the growth
is approximate, and it is not used when the share count does not fit Yahoo's own trailing EPS (a second share class, an ADR ratio). When
there is still nothing to look back on, the panel says what Yahoo's statements held and lacked, instead of one generic line. Yahoo's own
EPS is used whenever it sent two years or more, so a company that worked before gives the same panel. Display only: no number in the
model, no score, label, gate or entry price changes, and nothing new is requested from Yahoo.

Version 2.9.0 adds to the look-back what the price really did over the next one and two years, set beside the EPS change and the P/E
change: the price change is the EPS change times the P/E change, so a gain can be told apart as earnings growth or a rising P/E, and
a fall as lost earnings or a falling P/E. It uses the year-end closes the look-back already has; display only, nothing new is asked
of Yahoo, and no number in the model, no score, label, gate or entry price changes.

Version 2.9.1 stops a stray touch from changing the valuation. On a phone the sliders sit in the way of the thumb that scrolls the
page, and a touch that landed on one moved it and so moved the three numbers. The six valuation sliders (and the long-horizon what-if
sliders) are now locked until a switch above them is turned on: a locked slider, the growth-basis switch and the Reset button do
nothing when touched. A new run locks them again, and a line under the switch names any setting that is not at its default. Display
only: the model, the scores, the labels, the gates and the entry price are exactly what they were.

Version 2.10.0 adds a Hidden risks tab, for what a balance sheet does not say on its face. Display only: no score, label, gate, valuation
or entry price changes, and nothing new is fetched from Yahoo:
  * Nine checks   - worked out from the annual statements the app has already loaded: cash from operations against profit, receivables
                     against sales, stock and payables against the cost of goods sold, goodwill and other intangibles against assets and
                     equity, reported against normalised profit, the tax rate, share-based pay against cash from operations, and minority
                     interest and preferred shares against total equity. Each row shows the numbers behind it, says why it matters and where
                     to look, and sits under Look closer, Nothing unusual or Cannot be checked. Where Yahoo has no figure the row says so:
                     a missing line is never read as zero and nothing is estimated. The cut-offs are rules of thumb. Debt due within a year
                     and interest cover stay on the Stress tests tab.
  * What no statement can show - a short list for the company's market (shares pledged by the owners, contingent liabilities, deals with
                     related companies and the auditor's remarks for an Indian stock; the sections of the annual report for a US stock),
                     with where to read each one.

Version 2.10.1 makes the app tougher when Yahoo's quote service does not answer. Nothing in the model, the scores, the labels, the gates
or the entry price changes:
  * Asks again    - when the quote service refuses, or answers without a price, or without any earnings figure although the income
                     statement shows earnings, the app waits four seconds and asks once more, on a new request and with a fresh crumb (the
                     access token Yahoo hands out before it answers a quote request). A whole answer on either ask is used and kept for an
                     hour, as before.
  * No half answers - an answer that is still incomplete on the second ask is used for that run but never kept, so the one-hour memory
                     cannot hold a half answer and the next run asks Yahoo again.
  * Which step    - the Why line of the reduced-data note says that the quote service was asked twice and which step Yahoo refused, with
                     the status it answered (the crumb or the quote itself), read from what the Yahoo library logs, so a refusal is no
                     longer a guess. Nothing extra is asked of Yahoo for it.

Design rules
  * Nothing is invented. A metric that cannot be sourced shows "n/a", is left out of the score and
    the remaining weights are rescaled. Data coverage is shown next to every score.
  * Every underlying metric is used once (no double counting).
  * Safety gates cap the result however high the composite score is.
  * Banks, insurers and REITs are blocked by default; utilities and cyclicals get a caution.
  * Output is a screen result (Strong / Mixed / Weak), not a buy or sell call.
"""
from __future__ import annotations

import html as html_lib
import inspect
import json
import logging
import math
import re
import threading
import time
import urllib.request
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from typing import Optional

import pandas as pd
import plotly.express as px
import streamlit as st
import yfinance as yf

st.set_page_config(
    page_title="Stock Screener",
    page_icon="🛡️",
    layout="centered",
    initial_sidebar_state="collapsed",
    menu_items={"Get help": None, "Report a bug": None,
                "About": "Anti-Fragile Stock & Startup Screener. A screening tool for research and education, not investment advice."},
)

# ══════════════════════════════════════════════════════════════════════════════
# 1. CONFIGURATION  (tune thresholds here)
# ══════════════════════════════════════════════════════════════════════════════
CACHE_TTL = 60 * 60            # seconds a Yahoo snapshot stays cached
MIN_COVERAGE_PUBLIC = 0.70     # share of pillar weight that must have data to issue a result
MIN_COVERAGE_VENTURE = 0.65
STRONG_MIN = 3.8               # composite >= this -> Strong
MIXED_MIN = 3.0                # composite >= this -> Mixed, otherwise Weak
ROUTE_GROWTH_MIN = 0.15        # loss-making and revenue growth >= this -> Venture lens
MIN_PE = 15.0                  # lowest exit P/E the PEG rule can produce (about the long-run market average).
                               # PEG logic breaks down at low growth (5% growth would imply 7.5x), so it is floored.
EPS_GROWTH_FADE = 0.85         # year-2 EPS growth = year-1 growth x this
PROJECTION_YEARS = 5
PROJECTION_GROWTH_CAP = 1.5    # starting growth used in the venture projection is capped at 150%
DEFAULT_FADE = 0.80
DEFAULT_COST_RATIO = 0.60

# Reduced-data mode (version 2.4.1): used only when Yahoo's quote service does not answer a symbol.
QUOTE_MIN_FIELDS = 8           # a real equity has 100+ quote fields; fewer than this means Yahoo answered badly
REBUILD_PERIOD = "1y"          # price history asked for when the quote service is refused
REBUILD_STALE_DAYS = 10        # a last close older than this means the symbol is not trading (delisted or suspended)
REBUILD_PS_MIN = 0.05          # market cap / revenue outside this band means the price and the statements are
REBUILD_PS_MAX = 200.0         # probably in different currencies (an ADR, for example), so price-based figures are left out
QUOTE_TRIES = 2                # asks of the quote service in one run before the answer is judged (version 2.10.1)
QUOTE_RETRY_PAUSE = 4.0        # seconds between two asks: a refusal is often a short rate-limit window
YAHOO_SECTORS = ("Technology", "Financial Services", "Healthcare", "Consumer Cyclical", "Consumer Defensive", "Industrials",
                 "Basic Materials", "Energy", "Utilities", "Real Estate", "Communication Services")     # Yahoo's eleven names

# Macro overlay (version 2). All of it is optional and off by default.
APP_VERSION = "2.10.1 (asks Yahoo's quote service a second time when it refuses or answers with holes, never keeps a half answer for an hour, and names the step Yahoo refused in the reduced-data note; a Hidden risks tab: nine checks on what the balance sheet does not say on its face, with the numbers behind each, and a list of what no statement can show; the valuation sliders are locked until you unlock them, so a stray touch cannot change a number; the look-back shows what the price did over the next one and two years beside the change in EPS and in P/E; the look-back works out EPS from net income when Yahoo sends none, and says what Yahoo did send when there is nothing to look back on; a look-back on the Valuation tab: what the price needed at each recent year-end against the earnings that came; the pinned strip reads on any phone setting and the text in the valuation boxes is larger; a way round a missing earnings figure, and a line saying what Yahoo sent when no valuation can be made; valuation views: what the price needs, bear/base/bull, long-horizon what-if; SEC email box at the top of Settings; filing notes at the top of US results; live valuation sliders; phone layout, macro, context, filings and company search)"
MACRO_TTL = 3 * 60 * 60        # seconds fetched macro data stays cached
HTTP_TIMEOUT = 10              # seconds to wait for FRED before giving up on it
REQ_RETURN_MIN = 0.08          # a rate-linked required return is held inside this band
REQ_RETURN_MAX = 0.15
FLOOR_PE_MIN = 10.0            # a rate-linked exit-multiple floor is held inside this band
FLOOR_PE_MAX = 25.0
DEFAULT_ERP = 0.055            # equity risk premium added to the 10-year yield (published estimates run about 4% to 6%)
DEFAULT_G_US = 0.03            # long-run growth used for the floor: US-dollar stocks
DEFAULT_G_IN = 0.05            # same for Indian stocks (higher inflation, so higher nominal growth)
DEFAULT_SHOCK = 0.02           # rate rise used by the interest-cover stress test (2 percentage points)
COVER_RISK, COVER_WATCH = 1.5, 3.0            # same cut-offs as the interest-coverage safety gates
CYC_DROP_WATCH, CYC_DROP_RISK = -0.15, -0.30  # worst year-over-year fall in operating income
CYC_RANGE_WATCH, CYC_RANGE_RISK = 0.04, 0.08  # spread between the best and worst operating margin
CAUTION_VIX = {"US": 25.0, "IN": 20.0}        # volatility-index levels usually read as elevated
CAUTION_CPI = {"US": 0.04, "IN": 0.06}        # inflation levels treated as high
CAUTION_DRAWDOWN = -0.10       # an index 10% or more below its 52-week high
CAUTION_UNEMP_RISE = 0.5       # unemployment up half a point or more from its 12-month low
REG_LEVELS = ["Not assessed", "Low", "Moderate", "High"]

MODE_PUBLIC = "Public equity screen (profitable companies)"
MODE_VENTURE = "Pre-profit / venture lens"
MODE_MACRO = "Macro backdrop (US and India)"
SRC_MANUAL = "Manual inputs"
SRC_TICKER = "Public ticker (auto-fetch)"
LOSS_AUTO = "Auto: growth companies go to the venture lens"
LOSS_VENTURE = "Always use the venture lens"
LOSS_SCREEN = "Always run the quality screen (capped at Weak)"
LOSS_OPTIONS = [LOSS_AUTO, LOSS_VENTURE, LOSS_SCREEN]

GROWTH_BASES = {
    "Conservative: lower of NI / revenue CAGR": min,
    "Balanced: average": lambda xs: sum(xs) / len(xs),
    "Optimistic: higher": max,
}

TAM_OPTIONS = ["Massive (10B+)", "Large (1B to 10B)", "Niche (under 1B)"]
TAM_UNKNOWN = "Unknown (leave out of score)"
TAM_CHOICES = TAM_OPTIONS + [TAM_UNKNOWN]
TAM_SCORES = {TAM_OPTIONS[0]: 5, TAM_OPTIONS[1]: 3, TAM_OPTIONS[2]: 1}

LABELS = {"strong": "Strong", "mixed": "Mixed", "weak": "Weak", "insufficient": "Insufficient data"}

# Sector / industry rules. "exclude" blocks the screen unless the user ticks the override;
# "caution" runs it with a warning. Yahoo files lenders and payment networks under the same sector,
# so Financial Services is decided by industry rather than blocked wholesale.
LENDER_KEYWORDS = ("Bank", "Insurance", "Mortgage", "Credit Services", "Capital Markets", "Thrift", "Conglomerate")
LENDER_TEXT = (
    "Banks, insurers, NBFCs and other lenders run on deposits and leverage, so gross margin, debt/equity "
    "and free cash flow do not mean what this rubric assumes. Use a bank-specific lens (net interest "
    "margin, gross/net NPA, capital adequacy, ROA, price/book). Yahoo files payment networks such as Visa "
    "and Mastercard under the same industry even though they do not lend: tick the Run anyway box under Settings (Screen tab) to "
    "run them anyway."
)
FIN_CAUTION_TEXT = (
    "Financial-sector business model: gross margin and debt/equity may not be meaningful, so some "
    "pillars can read low for structural reasons."
)
REAL_ESTATE_TEXT = (
    "Real-estate and REIT cash flow and leverage are structurally different (depreciation, mortgage "
    "debt, FFO), so this rubric would mislead."
)
CYCLICAL_TEXT = "Cyclical sector: trailing margins and returns may reflect a commodity peak or trough."
UTILITY_TEXT = (
    "Regulated utilities carry high debt and capex by design, which this rubric penalises. "
    "Read low scores in that light."
)


def sector_rule(sector, industry=""):
    """Return (rule, explanation) for sectors the rubric fits poorly, else None."""
    sector, industry = sector or "", industry or ""
    if sector == "Financial Services":
        unknown = industry in ("", "Unknown")
        brokers = "Insurance Brokers" in industry
        if unknown or (any(k in industry for k in LENDER_KEYWORDS) and not brokers):
            return "exclude", LENDER_TEXT
        return "caution", FIN_CAUTION_TEXT
    if sector == "Real Estate":
        return "exclude", REAL_ESTATE_TEXT
    if sector == "Utilities":
        return "caution", UTILITY_TEXT
    if sector in ("Energy", "Basic Materials"):
        return "caution", CYCLICAL_TEXT
    return None

DISCLAIMER = (
    "Educational screening tool, not investment advice or a research report. Data comes from Yahoo "
    "Finance through the unofficial yfinance library and can be delayed, incomplete or wrong, "
    "especially for Indian tickers. Thresholds are uncalibrated heuristics. Check company filings "
    "before acting, and speak to a licensed adviser where the rules of your jurisdiction require it."
)


# ══════════════════════════════════════════════════════════════════════════════
# 2. SMALL UTILITIES
# ══════════════════════════════════════════════════════════════════════════════
class DataError(Exception):
    """A usable data snapshot could not be built (bad ticker, empty response, ...)."""


class QuoteRefused(DataError):
    """Yahoo's quote service did not answer usefully for a symbol: it raised, or it sent back almost nothing. The
    statements, the price history and Yahoo's search may still answer, so a snapshot can be rebuilt from them. `why` is
    one plain line for the Technical details box, and `rate_limited` says whether Yahoo named rate limiting."""

    def __init__(self, message, why="", rate_limited=False, steps=""):
        super().__init__(message)
        self.why = why
        self.rate_limited = rate_limited
        self.steps = steps                     # which step Yahoo refused, from what yfinance logged (version 2.10.1)


class QuoteHalf(DataError):
    """Yahoo's quote service answered, but with a hole a whole answer does not have (see quote_half). `snapshot` is what could be built
    from the answer. It is raised, not returned, so that nothing is cached: the next run asks Yahoo again."""

    def __init__(self, message, snapshot):
        super().__init__(message)
        self.snapshot = snapshot


class PartsIncomplete(DataError):
    """Raised by fetch_rebuild_parts when any piece was refused or missing, so that what did arrive is used now but is
    never cached. `parts` holds it."""

    def __init__(self, parts):
        super().__init__("some of the data used to rebuild a snapshot did not arrive")
        self.parts = parts


class YahooUnavailable(DataError):
    """Yahoo gave nothing usable for a symbol. The message is safe to show; `details` are short lines for the
    Technical details box."""

    def __init__(self, message, details=()):
        super().__init__(message)
        self.details = list(details)


def num(x):
    """Return x as a finite float, else None (handles None, NaN, inf, 'Infinity', strings)."""
    if x is None or isinstance(x, bool):
        return None
    try:
        v = float(x)
    except (TypeError, ValueError):
        return None
    return v if math.isfinite(v) else None


def first_num(d, *keys):
    for k in keys:
        v = num(d.get(k))
        if v is not None:
            return v
    return None


def coalesce(*vals):
    for v in vals:
        if v is not None:
            return v
    return None


def pos(x):
    """Keep only strictly positive values (prices and market caps can never be zero or negative)."""
    return x if x is not None and x > 0 else None


def nz(x):
    """Treat an exact zero as missing. Yahoo reports 0 for margins it could not compute (for example
    when a company has no gross-profit line), and a real margin is never exactly zero."""
    return None if x is None or x == 0 else x


def fmt_pct(v, d=1):
    return "n/a" if v is None else f"{v * 100:.{d}f}%"


def fmt_x(v, d=1):
    return "n/a" if v is None else f"{v:.{d}f}x"


def fmt_price(v, sym="$"):
    return "n/a" if v is None else f"{sym}{v:,.2f}"


def fmt_big(v, sym="$"):
    """Compact money: $1.20B, ₹12,345 Cr."""
    if v is None:
        return "n/a"
    sign, a = ("-" if v < 0 else ""), abs(v)
    if sym == "₹":
        return f"{sign}₹{a / 1e7:,.0f} Cr" if a >= 1e7 else f"{sign}₹{a:,.0f}"
    for div, suffix in ((1e12, "T"), (1e9, "B"), (1e6, "M"), (1e3, "K")):
        if a >= div:
            return f"{sign}{sym}{a / div:,.2f}{suffix}"
    return f"{sign}{sym}{a:,.2f}"


def fmt_mm(v, sym="$"):
    """Format a value that is stored in millions."""
    return "n/a" if v is None else fmt_big(v * 1e6, sym)


CURRENCY_SYMBOLS = {
    "USD": "$", "INR": "₹", "EUR": "€", "GBP": "£", "JPY": "¥",
    "CNY": "¥", "CAD": "C$", "AUD": "A$", "HKD": "HK$", "SGD": "S$",
}


def currency_symbol(code, ticker=""):
    if code in CURRENCY_SYMBOLS:
        return CURRENCY_SYMBOLS[code]
    if not code:
        return "₹" if ticker.endswith((".NS", ".BO")) else "$"
    return f"{code} "


def esc(text):
    """Streamlit renders $...$ as LaTeX; escape dollar signs in markdown text."""
    return text.replace("$", "\\$")


def say(kind, text):
    """Show an info / success / warning / error box with dollar signs escaped."""
    getattr(st, kind)(esc(text))


# ══════════════════════════════════════════════════════════════════════════════
# 3. DATA LAYER  (yfinance -> plain numbers; everything below is pure and testable)
# ══════════════════════════════════════════════════════════════════════════════
def stmt_series(df, *labels):
    """Oldest-to-newest [(period_end, value)] for the first row label found in a yfinance statement."""
    if not isinstance(df, pd.DataFrame) or df.empty:
        return []
    for label in labels:
        if label not in df.index:
            continue
        row = df.loc[label]
        if isinstance(row, pd.DataFrame):  # duplicated row labels
            row = row.iloc[0]
        row = pd.to_numeric(row, errors="coerce").dropna()
        pts = [(idx, float(v)) for idx, v in row.items() if math.isfinite(v)]
        try:
            pts.sort(key=lambda p: p[0])
        except TypeError:
            pass
        if pts:
            return pts
    return []


def latest(df, *labels):
    pts = stmt_series(df, *labels)
    return pts[-1][1] if pts else None


def margin_series(num_pts, den_pts):
    den = dict(den_pts)
    return [(d, n / den[d]) for d, n in num_pts if d in den and den[d] > 0]


def cagr(points, min_points=3):
    """Compound annual growth across (date, value) points -> (rate, years); (None, 0) if not computable."""
    if len(points) < min_points:
        return None, 0
    (d0, v0), (d1, v1) = points[0], points[-1]
    if v0 <= 0 or v1 <= 0:
        return None, 0
    try:
        years = (pd.Timestamp(d1) - pd.Timestamp(d0)).days / 365.25
    except Exception:
        years = len(points) - 1
    if years < 1:
        return None, 0
    return (v1 / v0) ** (1 / years) - 1, int(round(years))


def fcf_series(cf):
    pts = stmt_series(cf, "Free Cash Flow")
    if pts:
        return pts
    ocf = dict(stmt_series(cf, "Operating Cash Flow", "Cash Flow From Continuing Operating Activities"))
    capex = dict(stmt_series(cf, "Capital Expenditure"))
    return [(d, ocf[d] - abs(capex[d])) for d in sorted(ocf) if d in capex]


def avg_return_on_capital(inc, bal, n_years=3):
    """Average ROIC = EBIT x (1 - tax) / invested capital over the latest n_years."""
    ebit = dict(stmt_series(inc, "EBIT", "Operating Income"))
    tax_calc = dict(stmt_series(inc, "Tax Rate For Calcs"))
    pretax = dict(stmt_series(inc, "Pretax Income"))
    tax = dict(stmt_series(inc, "Tax Provision"))
    inv = dict(stmt_series(bal, "Invested Capital"))
    debt = dict(stmt_series(bal, "Total Debt"))
    eq = dict(stmt_series(bal, "Stockholders Equity", "Common Stock Equity"))
    cash = dict(stmt_series(bal, "Cash Cash Equivalents And Short Term Investments", "Cash And Cash Equivalents"))
    vals = []
    for d in sorted(ebit):
        ic = inv.get(d)
        if ic is None and d in debt and d in eq:
            ic = debt[d] + eq[d] - cash.get(d, 0.0)
        if ic is None or ic <= 0:
            continue
        rate = tax_calc.get(d)
        if rate is None and pretax.get(d, 0) > 0 and d in tax:
            rate = tax[d] / pretax[d]
        rate = 0.25 if rate is None else min(max(rate, 0.0), 0.40)
        vals.append(ebit[d] * (1 - rate) / ic)
    vals = vals[-n_years:]
    return (sum(vals) / len(vals), len(vals)) if vals else (None, 0)


def avg_roe(inc, bal, n_years=3):
    ni = dict(stmt_series(inc, "Net Income", "Net Income Common Stockholders"))
    eq = dict(stmt_series(bal, "Stockholders Equity", "Common Stock Equity"))
    vals = [ni[d] / eq[d] for d in sorted(ni) if d in eq and eq[d] > 0][-n_years:]
    return (sum(vals) / len(vals), len(vals)) if vals else (None, 0)


def share_trend(points):
    """Annual change in share count -> (rate, note). Rejects series that look split-distorted."""
    if len(points) < 3:
        return None, "Fewer than 3 years of share-count data."
    vals = [v for _, v in points]
    for a, b in zip(vals, vals[1:]):
        if a <= 0 or abs(b / a - 1) > 0.35:
            return None, "Share count jumps by more than 35% in a year (likely a split), so it is excluded."
    rate, _ = cagr(points)
    return rate, ""


STATEMENT_ATTRS = (("income", "financials"), ("balance", "balance_sheet"), ("cashflow", "cashflow"))


def quote_answered(info):
    """True when Yahoo's quote service really answered: more than a handful of fields, and a price or a name among them.
    A refused request often comes back as a dict that holds a single empty field, which is just as truthy as a real one."""
    return (isinstance(info, dict) and len(info) >= QUOTE_MIN_FIELDS
            and (first_num(info, "currentPrice", "regularMarketPrice", "previousClose") is not None
                 or bool(info.get("longName") or info.get("shortName"))))


def statement_frames(tk):
    """The three annual statements of a yfinance Ticker -> ({"income", "balance", "cashflow"} frames, error lines).
    A statement Yahoo does not have, or refuses, is an empty frame, so it only lowers data coverage."""
    frames, errors = {}, []
    for key, attr in STATEMENT_ATTRS:
        try:
            df = getattr(tk, attr)
        except Exception as exc:  # noqa: BLE001 - statements are optional
            df = None
            errors.append(f"{attr}: {type(exc).__name__}")
        frames[key] = df if isinstance(df, pd.DataFrame) else pd.DataFrame()
    return frames, errors


class YahooLogCatcher(logging.Handler):
    """Collects what yfinance logs (warnings and errors only, and only on the thread that asks) while one question is put to Yahoo. The
    library swallows most refusals and hands back an almost empty answer, so this is how the app learns which step Yahoo refused. It is
    attached for the length of one question and always taken off again (see ask_info)."""

    def __init__(self):
        super().__init__(level=logging.WARNING)
        self.records = []                      # [(level number, text cut to 300 characters)], twelve at most
        self._thread = threading.get_ident()

    def emit(self, record):
        try:
            if record.thread == self._thread and len(self.records) < 12:
                self.records.append((record.levelno, _text(record.getMessage(), 300)))
        except Exception:  # noqa: BLE001 - a logging problem must never reach the screen
            pass


def ask_info(tk):
    """One question to Yahoo's quote service -> (info, error, records). `error` is the exception it raised, else None. `records` is what
    yfinance logged on this thread meanwhile (YahooLogCatcher). The catcher is always taken off the logger again."""
    catcher = YahooLogCatcher()
    log = logging.getLogger("yfinance")
    log.addHandler(catcher)
    try:
        return tk.info, None, catcher.records
    except Exception as exc:  # noqa: BLE001 - yfinance raises when Yahoo rate-limits
        return None, exc, catcher.records
    finally:
        log.removeHandler(catcher)


HTTP_WORDS = {401: "Unauthorized", 403: "Forbidden", 404: "Not Found", 429: "Too Many Requests", 500: "Internal Server Error",
              502: "Bad Gateway", 503: "Service Unavailable", 504: "Gateway Timeout"}
STATUS_IN_LOG = re.compile(r"(?<![\w.])([45]\d\d)(?![\w.])")


def refusal_steps(records):
    """What yfinance logged while it asked for one quote -> (text, rate_limited). The text names the step Yahoo refused and the status it
    answered with, for the Why line: "crumb step: 429 Too Many Requests; quote step: 401 Unauthorized". The crumb is the access token
    Yahoo hands out before it answers a quote request, and the library asks for it first. Only a status number and a word from
    HTTP_WORDS are ever copied, never the logged text, so nothing a server sent can reach the screen. A line that names no status
    says nothing."""
    found = {"crumb step": [], "quote step": []}
    limited = False
    for record in records if isinstance(records, (list, tuple)) else ():
        if not (isinstance(record, (list, tuple)) and len(record) == 2 and isinstance(record[0], int) and isinstance(record[1], str)):
            continue
        level, text = record
        lower = text.lower()
        if level >= logging.ERROR:
            step = "quote step"
        elif level >= logging.WARNING and ("crumb" in lower or "cookie" in lower):
            step = "crumb step"
        else:
            continue
        hit = STATUS_IN_LOG.search(text)
        code = int(hit.group(1)) if hit else (429 if "too many requests" in lower else None)
        if code is None:
            continue
        limited = limited or code == 429
        label = f"{code} {HTTP_WORDS[code]}" if code in HTTP_WORDS else str(code)
        if label not in found[step]:
            found[step].append(label)
    parts = [f"{step}: {' and '.join(labels)}" for step, labels in found.items() if labels]
    return "; ".join(parts)[:160], limited


def refusal_why(why, steps, tries, pause):
    """The Why line of a refusal: what the quote service did, then in brackets how often it was asked and which step it refused."""
    notes = []
    if tries > 1:
        notes.append(("asked twice" if tries == 2 else f"asked {tries} times") + f", {pause:g} seconds apart")
    if steps:
        notes.append(steps)
    return f"{why} ({'; '.join(notes)})" if notes else why


def forget_yahoo_crumb(tk):
    """Make yfinance fetch a fresh crumb on its next request. After a refusal it can be left holding Yahoo's error text where the crumb
    should be, and one crumb is shared by every session on this server. It touches one private attribute of the library, so any
    surprise (another layout, no such attribute) only means that nothing is cleared. True when a crumb was cleared."""
    try:
        data = tk._data
        if getattr(data, "_crumb", None) is None:
            return False
        data._crumb = None
        return True
    except Exception:  # noqa: BLE001 - a library that keeps its crumb another way is left alone
        return False


def pause_between_asks(seconds):
    """Wait between two asks of Yahoo. A function of its own so that the tests can skip the wait."""
    if seconds > 0:
        time.sleep(seconds)


def quote_half(info, income):
    """True when a quote answer that passed quote_answered still has a hole the page cannot work around: no price (a name was enough to
    pass), or no trailing earnings per share, by any of the ways trailing_eps has, although the income statement holds annual earnings
    per share. Yahoo sends an earnings figure for any company that earns or loses money, so a missing one means that the answer lost
    part of itself. An ADR (price and financials in different currencies) is not asked about: the model skips per-share figures for it."""
    if not isinstance(info, dict):
        return False
    price = pos(first_num(info, "currentPrice", "regularMarketPrice", "previousClose"))
    if price is None:
        return True
    cur, fcur = info.get("currency"), info.get("financialCurrency")
    if cur and fcur and cur != fcur:
        return False
    annual = stmt_series(income, "Diluted EPS", "Basic EPS")
    return bool(annual) and trailing_eps(info, price, annual)[0] is None


def ask_quote_once(ticker, again=False):
    """One ask of Yahoo for a symbol: the quote service, then the three annual statements -> the snapshot. Raises QuoteRefused when the
    quote service raises or sends back almost nothing, and QuoteHalf (which carries the snapshot) when it answers with a hole (see
    quote_half). `again` is True for the second ask, which starts on a new Ticker and with a fresh crumb."""
    tk = yf.Ticker(ticker)
    if again:
        forget_yahoo_crumb(tk)
    info, error, records = ask_info(tk)
    steps, limited = refusal_steps(records)
    if error is not None:
        why = f"{type(error).__name__}: {_text(str(error), 100)}"
        limited = limited or re.search(r"RateLimit|Too Many Requests|\b429\b", why) is not None
        raise QuoteRefused(f"Yahoo's quote service raised an error for '{ticker}' ({why}).", why, limited, steps)
    if not quote_answered(info):
        n = len(info) if isinstance(info, dict) else 0
        why = f"the quote service sent back {n} field{'' if n == 1 else 's'} and no usable price or name"
        raise QuoteRefused(f"Yahoo's quote service did not answer usefully for '{ticker}' ({why}).", why, limited, steps)
    frames, _ = statement_frames(tk)
    snap = {
        "ticker": ticker,
        "info": dict(info),
        "fetched_at": datetime.now(timezone.utc).strftime("%d %b %Y %H:%M UTC"),
        **frames,
    }
    if quote_half(info, frames["income"]):
        raise QuoteHalf(f"Yahoo's quote service answered for '{ticker}' with a hole in the answer.", snap)
    return snap


@st.cache_data(ttl=CACHE_TTL, max_entries=64, show_spinner=False)
def fetch_quote_snapshot(ticker: str) -> dict:
    """Info and the three annual statements from Yahoo. When the quote service refuses, or answers with a hole a whole answer does not
    have, it is asked once more after a pause, on a new Ticker and with a fresh crumb. A whole answer on either ask is returned (and
    so cached). Raises QuoteRefused or QuoteHalf (so nothing is cached) when the last ask also fails."""
    problem = None
    for attempt in range(max(1, QUOTE_TRIES)):
        if attempt:
            pause_between_asks(QUOTE_RETRY_PAUSE)
        try:
            return ask_quote_once(ticker, attempt > 0)
        except (QuoteRefused, QuoteHalf) as exc:
            problem = exc
    if isinstance(problem, QuoteRefused):
        problem.why = refusal_why(problem.why, problem.steps, max(1, QUOTE_TRIES), QUOTE_RETRY_PAUSE)
    raise problem


@st.cache_data(ttl=CACHE_TTL, max_entries=32, show_spinner=False)
def fetch_rebuild_parts(ticker: str) -> dict:
    """What can be had without Yahoo's quote service: the three annual statements, a year of daily closes, and the
    symbol's name and sector from Yahoo's search service. Raises PartsIncomplete (which carries what did arrive, and so
    caches nothing) when any piece was refused or missing."""
    tk = yf.Ticker(ticker)
    frames, errors = statement_frames(tk)
    try:
        closes = _yahoo_closes(ticker, REBUILD_PERIOD)
    except Exception as exc:  # noqa: BLE001 - any failure leaves the price out
        closes = []
        errors.append(f"price history: {type(exc).__name__}")
    try:
        meta = fetch_quote_meta(ticker)
    except Exception as exc:  # noqa: BLE001 - any failure leaves the sector out
        meta = {}
        errors.append(f"search: {type(exc).__name__}")
    parts = {"frames": frames, "closes": closes, "meta": meta, "errors": errors,
             "fetched_at": datetime.now(timezone.utc).strftime("%d %b %Y %H:%M UTC")}
    if errors:
        raise PartsIncomplete(parts)
    return parts


def rebuild_info(ticker, frames, closes, meta):
    """Stand-in for the quote fields the screen reads, built from the statements, the price history and the search
    answer -> (info dict, notes). Only fields that can be sourced are produced. Every other field stays missing, so its
    pillar drops out and the remaining weights are rescaled, as for any company Yahoo lacks a figure for."""
    info, notes = {}, []
    for field, key in (("longName", "name"), ("sector", "sector"), ("industry", "industry")):
        if meta.get(key):
            info[field] = meta[key]
    if info.get("sector"):
        notes.append("Company name, sector and industry come from Yahoo's search service.")
    else:
        notes.append("Yahoo's search service gave no sector for this symbol.")
    price = closes[-1][1] if closes else None
    if price:
        info["currentPrice"] = price
        notes.append(f"The price is the last daily close ({closes[-1][0]}).")
    inc, bal = frames["income"], frames["balance"]
    ebitda = latest(inc, "EBITDA", "Normalized EBITDA")
    if ebitda is not None:
        info["ebitda"] = ebitda
    debt = latest(bal, "Total Debt")                       # the venture lens reads these two from the quote fields only
    if debt is not None:
        info["totalDebt"] = debt
    cash = latest(bal, "Cash Cash Equivalents And Short Term Investments", "Cash And Cash Equivalents")
    if cash is not None:
        info["totalCash"] = cash
    shares_pts = stmt_series(bal, "Ordinary Shares Number", "Share Issued")
    rev_pts = stmt_series(inc, "Total Revenue", "Operating Revenue")
    shares = shares_pts[-1][1] if shares_pts else None
    revenue = rev_pts[-1][1] if rev_pts else None
    cap = price * shares if (price and shares and shares > 0) else None
    if listing_scope(ticker) == "other":
        notes.append("Market cap, P/E, P/B and FCF yield are left out: for a listing outside the US and India the "
                     "price and the statements may be in different currencies.")
    elif cap is None or not revenue or revenue <= 0:
        notes.append("Market cap, P/E, P/B and FCF yield are left out: the share count or the revenue was missing.")
    elif not REBUILD_PS_MIN <= cap / revenue <= REBUILD_PS_MAX:
        notes.append("Market cap, P/E, P/B and FCF yield are left out: market cap against revenue looks implausible, "
                     "which usually means the price and the statements are in different currencies (an ADR, for example).")
    else:
        info["marketCap"] = cap
        notes.append("Market cap is the last close times the share count on the latest annual balance sheet.")
        eps_pts = stmt_series(inc, "Diluted EPS", "Basic EPS")
        if eps_pts:
            info["trailingEps"] = eps_pts[-1][1]
            notes.append("P/E and PEG use the latest annual earnings per share, not trailing twelve months.")
        equity_pts = stmt_series(bal, "Stockholders Equity", "Common Stock Equity")
        if equity_pts and equity_pts[-1][1] > 0:
            info["priceToBook"] = cap / equity_pts[-1][1]
    notes.append("Analyst consensus and insider ownership are not available in this mode, so those pillars are left out.")
    return info, notes


def lib_version(module):
    """The version text of an imported library, or 'unknown'."""
    return _text(getattr(module, "__version__", ""), 20) or "unknown"


def yahoo_unavailable(ticker, refused, errors):
    """The error for a symbol that nothing could be rebuilt for. Names the likely cause without claiming to know it."""
    details = [f"Quote service: {refused.why or str(refused)}"] + list(errors)
    details.append(f"yfinance {lib_version(yf)}, Streamlit {lib_version(st)}")
    if refused.rate_limited or any("RateLimit" in line for line in errors):
        message = ("Yahoo Finance is rate-limiting this server, which is common on shared cloud hosts. "
                   "Wait a few minutes and tap Run audit again.")
    else:
        message = (f"Yahoo Finance returned nothing usable for '{ticker}'. Check the symbol: Indian stocks need .NS (NSE) "
                   "or .BO (BSE), for example RELIANCE.NS. If the symbol is right, Yahoo is probably refusing requests "
                   "from the shared server this app runs on, so wait a few minutes and tap Run audit again.")
    return YahooUnavailable(message, details)


def rebuild_snapshot(ticker, refused):
    """The snapshot of a symbol whose quote Yahoo's quote service refused, rebuilt from what else Yahoo answers. It carries
    a "reduced" note that the screen shows. It needs a recent price, so a delisted symbol is not rated on old figures."""
    try:
        parts = fetch_rebuild_parts(ticker)
    except PartsIncomplete as partial:
        parts = partial.parts
    frames, meta, errors = parts["frames"], parts["meta"], parts["errors"]
    closes = [(day, px) for day, px in parts["closes"] if px > 0]       # a zero or negative bar is not a price
    if not closes:
        raise yahoo_unavailable(ticker, refused, errors)
    age = _days_between(closes[-1][0], datetime.now(timezone.utc).strftime("%Y-%m-%d"))
    if age > REBUILD_STALE_DAYS:
        raise YahooUnavailable(
            f"The latest price Yahoo has for '{ticker}' is from {closes[-1][0]}, so the symbol looks delisted or "
            "suspended. No result is issued.", [f"Quote service: {refused.why or str(refused)}"] + list(errors))
    info, notes = rebuild_info(ticker, frames, closes, meta)
    return {"ticker": ticker, "info": info, "fetched_at": parts["fetched_at"], **frames,
            "reduced": {"why": refused.why or str(refused), "notes": notes, "errors": list(errors)}}


def fetch_snapshot(ticker: str) -> dict:
    """The data snapshot for one symbol. Yahoo's quote service normally answers, and the result is cached for an hour.
    When it does not, the snapshot is rebuilt from the statements, the price history and the search service, and carries
    a "reduced" note. A rebuilt snapshot is not cached as a whole, so the next run asks the quote service again. An answer that is
    still incomplete after the second ask is used as it is, marked half=True, and is not cached either."""
    try:
        return fetch_quote_snapshot(ticker)
    except QuoteHalf as half:
        return dict(half.snapshot, half=True)
    except QuoteRefused as refused:
        return rebuild_snapshot(ticker, refused)


EPS_SOURCES = {        # what the Valuation tab says when the trailing EPS did not come from Yahoo's trailingEps
    "second": "taken from Yahoo's second earnings-per-share field, because its main one was missing",
    "pe": "worked out from the price and Yahoo's trailing P/E, because its earnings-per-share fields were missing",
    "ni_shares": "worked out from trailing net income and the share count, because Yahoo's earnings-per-share fields were missing",
    "annual": "the latest annual figure, not trailing twelve months, because Yahoo's earnings-per-share fields were missing",
}


def trailing_eps(info, price, annual_pts):
    """Trailing earnings per share -> (value, source). The source is None when Yahoo's own trailingEps was used, and otherwise a key
    of EPS_SOURCES. A figure Yahoo did send is never replaced, even when it is zero or negative. Only when trailingEps is missing
    are these tried, in this order: Yahoo's second EPS field; the price divided by Yahoo's trailing P/E; trailing net income
    divided by shares outstanding; the latest annual EPS from the income statement. The last two are in the reporting currency,
    so they are used only when the price and the financials are known to be in the same one."""
    eps = first_num(info, "trailingEps")
    if eps is not None:
        return eps, None
    eps = first_num(info, "epsTrailingTwelveMonths")
    if eps is not None:
        return eps, "second"
    pe = first_num(info, "trailingPE")
    if price and pe and pe > 0:
        return price / pe, "pe"
    cur, fcur = info.get("currency"), info.get("financialCurrency")
    if cur and fcur and cur == fcur:
        ni = first_num(info, "netIncomeToCommon")
        shares = next((v for v in (num(info.get(k)) for k in ("sharesOutstanding", "impliedSharesOutstanding")) if v and v > 0), None)
        if ni is not None and shares:
            return ni / shares, "ni_shares"
        if annual_pts:
            return annual_pts[-1][1], "annual"
    return None, None


def extract_public_metrics(snap):
    """Turn a snapshot into the plain metrics the public screen needs. Missing -> None, never a default."""
    info, inc, bal, cf = snap["info"], snap["income"], snap["balance"], snap["cashflow"]
    t = snap["ticker"]
    cur, fcur = info.get("currency"), info.get("financialCurrency")
    m = {
        "ticker": t,
        "fetched_at": snap["fetched_at"],
        "name": info.get("longName") or info.get("shortName") or t,
        "sector": info.get("sector") or "Unknown",
        "industry": info.get("industry") or "Unknown",
        "currency": cur,
        "fin_currency": fcur,
        "sym": currency_symbol(cur, t),
        "fin_sym": currency_symbol(fcur or cur, t),
        "currency_mismatch": bool(cur and fcur and cur != fcur),
        "price": pos(first_num(info, "currentPrice", "regularMarketPrice", "previousClose")),
        "market_cap": pos(first_num(info, "marketCap")),
        "pb": first_num(info, "priceToBook"),
        "roe_latest": first_num(info, "returnOnEquity"),
        "reduced": snap.get("reduced"),         # None normally; a dict when the quote service was refused (version 2.4.1)
        "half": bool(snap.get("half")),         # True when the quote answer still had a hole after the second ask (version 2.10.1)
    }

    # Income statement ---------------------------------------------------------
    rev_pts = stmt_series(inc, "Total Revenue", "Operating Revenue")
    ni_pts = stmt_series(inc, "Net Income", "Net Income Common Stockholders")
    gp_pts = stmt_series(inc, "Gross Profit")
    ebit_pts = stmt_series(inc, "EBIT", "Operating Income")
    int_pts = stmt_series(inc, "Interest Expense", "Interest Expense Non Operating")
    m["rev_ttm"] = coalesce(first_num(info, "totalRevenue"), rev_pts[-1][1] if rev_pts else None)
    m["ni_ttm"] = coalesce(first_num(info, "netIncomeToCommon"), ni_pts[-1][1] if ni_pts else None)
    m["rev_growth_yoy"] = first_num(info, "revenueGrowth")
    m["earn_growth"] = first_num(info, "earningsGrowth")

    gm_pts = margin_series(gp_pts, rev_pts)
    m["gross_margin"] = coalesce(nz(first_num(info, "grossMargins")), gm_pts[-1][1] if gm_pts else None)
    m["gm_trend_pp"] = (gm_pts[-1][1] - gm_pts[0][1]) * 100 if len(gm_pts) >= 3 else None
    om_pts = margin_series(ebit_pts, rev_pts)
    m["op_margin"] = coalesce(nz(first_num(info, "operatingMargins")), om_pts[-1][1] if om_pts else None)
    m["rev_cagr"], m["rev_years"] = cagr(rev_pts)
    m["ni_cagr"], m["ni_years"] = cagr(ni_pts)

    # Balance sheet and leverage -------------------------------------------------
    eq_pts = stmt_series(bal, "Stockholders Equity", "Common Stock Equity", "Total Equity Gross Minority Interest")
    m["equity"] = eq_pts[-1][1] if eq_pts else None
    m["total_debt"] = coalesce(first_num(info, "totalDebt"), latest(bal, "Total Debt"))
    m["cash"] = coalesce(
        first_num(info, "totalCash"),
        latest(bal, "Cash Cash Equivalents And Short Term Investments", "Cash And Cash Equivalents"),
    )
    de = first_num(info, "debtToEquity")  # Yahoo reports this as a percentage
    if de is None and m["total_debt"] is not None and m["equity"] and m["equity"] > 0:
        de = m["total_debt"] / m["equity"] * 100
    m["neg_equity"] = bool((m["equity"] is not None and m["equity"] <= 0) or (de is not None and de < 0))
    m["de"] = None if m["neg_equity"] else de

    ebit_latest = ebit_pts[-1][1] if ebit_pts else None
    int_latest = abs(int_pts[-1][1]) if int_pts else None
    m["no_debt"] = False
    if ebit_latest is not None and int_latest:
        m["int_cov"] = ebit_latest / int_latest
    elif m["total_debt"] is not None and m["total_debt"] <= 0:
        m["int_cov"], m["no_debt"] = 99.0, True
    else:
        m["int_cov"] = None

    ebitda = first_num(info, "ebitda")
    td, cash = m["total_debt"], m["cash"]
    m["nd_ebitda"] = (td - cash) / ebitda if (td is not None and cash is not None and ebitda and ebitda > 0) else None

    # Returns on capital ---------------------------------------------------------
    roic, n = avg_return_on_capital(inc, bal)
    if roic is not None:
        m["roc"], m["roc_label"] = roic, f"ROIC (avg {n}y)"
    else:
        roe, n = avg_roe(inc, bal)
        if roe is not None:
            m["roc"], m["roc_label"] = roe, f"ROE (avg {n}y)"
        elif m["roe_latest"] is not None and not m["neg_equity"]:
            m["roc"], m["roc_label"] = m["roe_latest"], "ROE (latest)"
        else:
            m["roc"], m["roc_label"] = None, "ROIC"

    # Cash flow ------------------------------------------------------------------
    fcf_pts = fcf_series(cf)[-4:]
    m["fcf_ttm"] = coalesce(first_num(info, "freeCashflow"), fcf_pts[-1][1] if fcf_pts else None)
    m["fcf_years"] = len(fcf_pts)
    m["fcf_neg_years"] = sum(1 for _, v in fcf_pts if v < 0)
    ni, fcf, mc = m["ni_ttm"], m["fcf_ttm"], m["market_cap"]
    m["fcf_conv"] = fcf / ni if (fcf is not None and ni is not None and ni > 0) else None
    # FCF is in the reporting currency and market cap in the trading currency: only compare if they match.
    m["fcf_yield"] = fcf / mc if (fcf is not None and mc and mc > 0 and not m["currency_mismatch"]) else None
    sbc = latest(cf, "Stock Based Compensation")
    rev_latest = rev_pts[-1][1] if rev_pts else None
    m["sbc_pct"] = sbc / rev_latest if (sbc is not None and rev_latest and rev_latest > 0) else None

    # Valuation ------------------------------------------------------------------
    m["eps_ttm"], m["eps_src"] = trailing_eps(info, m["price"], stmt_series(inc, "Diluted EPS", "Basic EPS"))
    pe = first_num(info, "trailingPE")
    if pe is None and m["price"] and m["eps_ttm"] and m["eps_ttm"] > 0:
        pe = m["price"] / m["eps_ttm"]
    m["pe_ttm"] = pe if (pe is not None and pe > 0) else None
    peg = next((v for v in (num(info.get("pegRatio")), num(info.get("trailingPegRatio"))) if v is not None and v > 0), None)
    m["peg_source"] = "Yahoo"
    if peg is None and m["pe_ttm"] and m["ni_cagr"] and m["ni_cagr"] >= 0.03:
        peg, m["peg_source"] = m["pe_ttm"] / (m["ni_cagr"] * 100), "P/E ÷ NI CAGR"
    m["peg"] = peg

    # Governance and sentiment ------------------------------------------------------
    ins = first_num(info, "heldPercentInsiders")
    m["insider_pct"] = ins * 100 if ins is not None else None
    m["share_cagr"], m["share_note"] = share_trend(stmt_series(bal, "Ordinary Shares Number", "Share Issued"))
    mean, n_an = first_num(info, "recommendationMean"), first_num(info, "numberOfAnalystOpinions")
    m["analyst_mean"] = mean if (mean is not None and n_an is not None and n_an >= 3) else None
    m["analyst_n"] = n_an
    m["analyst_target"] = first_num(info, "targetMeanPrice")  # shown for reference only, never used for valuation
    return m


# ══════════════════════════════════════════════════════════════════════════════
# 3b. MACRO DATA LAYER  (optional: a failed fetch can never change a stock's score)
# ══════════════════════════════════════════════════════════════════════════════
def fred_start():
    """Start date for FRED requests: 1 January two years back, so the cache key stays stable all year."""
    return f"{datetime.now(timezone.utc).year - 2}-01-01"


def parse_fred_csv(text):
    """FRED graph CSV -> [(date, value)], oldest first. Columns are read by position (FRED has renamed its header
    before) and '.' marks a missing observation. A line that is not 'date,number' is skipped, so an HTML error page
    gives an empty list rather than nonsense."""
    rows = []
    for i, line in enumerate((text or "").splitlines()):
        parts = line.split(",")
        if i == 0 or len(parts) < 2:
            continue
        d, v = parts[0].strip(), num(parts[1].strip())
        if v is not None and len(d) == 10 and d[4] == "-" and d[7] == "-":
            rows.append((d, v))
    return rows


@st.cache_data(ttl=MACRO_TTL, max_entries=32, show_spinner=False)
def fetch_fred(series_id: str, start: str) -> list:
    """One FRED series as [(date, value)]. Raises (and so is not cached) when FRED cannot be reached."""
    url = f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={series_id}&cosd={start}"
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; stock-screener)"})
    with urllib.request.urlopen(request, timeout=HTTP_TIMEOUT) as response:
        text = response.read().decode("utf-8", errors="replace")
    rows = parse_fred_csv(text)
    if not rows:
        raise DataError(f"FRED returned no usable data for {series_id}.")
    return rows


def _yahoo_closes(symbol, period):
    """Daily closes of a Yahoo symbol as [(date, close)], oldest first. Raises DataError when there are none."""
    hist = yf.Ticker(symbol).history(period=period, auto_adjust=False)
    if not isinstance(hist, pd.DataFrame) or hist.empty or "Close" not in hist.columns:
        raise DataError(f"Yahoo returned no price history for {symbol}.")
    closes = pd.to_numeric(hist["Close"], errors="coerce").dropna()
    pts = [(pd.Timestamp(idx).strftime("%Y-%m-%d"), float(v)) for idx, v in closes.items() if math.isfinite(v)]
    if not pts:
        raise DataError(f"Yahoo returned no usable closes for {symbol}.")
    return pts


@st.cache_data(ttl=MACRO_TTL, max_entries=16, show_spinner=False)
def fetch_market_close(symbol: str, period: str) -> list:
    """Daily closes of a Yahoo symbol (an index, a volatility index or a yield) as [(date, close)]."""
    return _yahoo_closes(symbol, period)


def yield_reading(sym, fred_id, get_mkt, get_fred, errors):
    """Latest yield in percent -> (value, as_of, source), or None. Yahoo first, FRED as the backup."""
    attempts = (
        (f"Yahoo {sym}", lambda: get_mkt(sym, "1mo")),
        (f"FRED {fred_id}", lambda: get_fred(fred_id, fred_start())),
    )
    for source, fetch in attempts:
        try:
            as_of, v = fetch()[-1]
        except Exception as exc:  # noqa: BLE001 - any network or parsing problem just moves on to the next source
            errors.append(f"{source}: {type(exc).__name__}")
            continue
        if 0 < v < 25:
            return v, as_of, source
        errors.append(f"{source}: implausible yield")
    return None


def trend_stats(pts):
    """[(date, close)] oldest first -> last close, its date, gap to the 200-day average and to the 52-week high."""
    if not pts:
        return None
    closes = [v for _, v in pts]
    last = closes[-1]
    ma200 = sum(closes[-200:]) / 200 if len(closes) >= 200 else None
    high = max(closes[-252:])
    return {"last": last, "as_of": pts[-1][0],
            "vs_ma200": (last / ma200 - 1) if ma200 else None,
            "drawdown": (last / high - 1) if high > 0 else None}


def yoy_change(rows):
    """Monthly [(date, value)] -> (date, change over the same month a year earlier), or None."""
    if not rows:
        return None
    d1, v1 = rows[-1]
    prior = dict(rows).get(f"{int(d1[:4]) - 1}{d1[4:]}")
    return (d1, v1 / prior - 1) if prior and prior > 0 else None


def rise_from_low(rows, window=12):
    """[(date, value)] -> (date, latest value minus the lowest of the last `window` readings), or None."""
    if len(rows) < 3:
        return None
    return rows[-1][0], rows[-1][1] - min(v for _, v in rows[-window:])


def _pct1(v):
    return f"{v:.1f}%"


def _pct2(v):
    return f"{v:.2f}%"


def _gap(v):
    """Gap to a high, shown as a plain negative number (0.0% when at the high, never '-0.0%')."""
    return f"{round(v, 1) + 0.0:.1f}%"


def macro_row(key, label, value, disp, as_of="", source="", rule="", signal=None):
    """One line of the macro panel. signal: True = caution active, False = not, None = not a signal or no data."""
    return {"key": key, "label": label, "value": value, "disp": disp, "as_of": as_of, "source": source,
            "rule": rule, "signal": signal}


def add_reading(rows, key, label, reading, fmt, rule="", signal=None, missing="n/a"):
    """reading = (value, as_of, source) or None."""
    if reading is None:
        rows.append(macro_row(key, label, None, missing))
        return
    v, as_of, source = reading
    rows.append(macro_row(key, label, v, fmt(v), as_of, source, rule, signal(v) if signal else None))


def collect_macro(mc, get_mkt=None, get_fred=None):
    """US and India readings -> {"us": [rows], "in": [rows], "y10": {"US": fraction or None, "IN": ...},
    "errors": [...], "fetched_at": text}. Each indicator is fetched on its own, so one failure leaves the rest."""
    get_mkt = get_mkt or fetch_market_close
    get_fred = get_fred or fetch_fred
    errors, start = [], fred_start()

    def fetch(fn, *args):
        try:
            return fn(*args)
        except Exception as exc:  # noqa: BLE001 - one failed indicator must not hide the others
            errors.append(f"{args[0]}: {type(exc).__name__}")
            return None

    def latest_of(rows, source):
        return (rows[-1][1], rows[-1][0], source) if rows else None

    def index_rows(out, key, name, symbol):
        ts = trend_stats(fetch(get_mkt, symbol, "1y"))
        source = f"Yahoo {symbol}"
        ma = None if ts is None or ts["vs_ma200"] is None else (ts["vs_ma200"] * 100, ts["as_of"], source)
        add_reading(out, key + "_ma", f"{name} vs its 200-day average", ma, lambda v: f"{v:+.1f}%",
                    "below the 200-day average", lambda v: v < 0)
        dd = None if ts is None or ts["drawdown"] is None else (ts["drawdown"] * 100, ts["as_of"], source)
        add_reading(out, key + "_dd", f"{name} vs its 52-week high", dd, _gap,
                    f"{abs(CAUTION_DRAWDOWN) * 100:.0f}% or more below the high", lambda v: v <= CAUTION_DRAWDOWN * 100)

    # United States ------------------------------------------------------------------------------
    us = []
    override = mc.get("us_y10")
    y10 = (override * 100, "", "entered by you") if override else yield_reading("^TNX", "DGS10", get_mkt, get_fred, errors)
    y3m = yield_reading("^IRX", "DTB3", get_mkt, get_fred, errors)
    add_reading(us, "y10", "10-year Treasury yield", y10, _pct2)
    add_reading(us, "y3m", "3-month Treasury bill yield", y3m, _pct2)
    curve = (y10[0] - y3m[0], max(y10[1], y3m[1]), "calculated") if (y10 and y3m) else None
    add_reading(us, "curve", "Yield curve (10-year minus 3-month)", curve, lambda v: f"{v:+.2f} pts",
                "10-year below 3-month (inverted)", lambda v: v < 0)
    add_reading(us, "ff", "Fed funds rate (effective)", latest_of(fetch(get_fred, "DFF", start), "FRED DFF"), _pct2)
    yoy = yoy_change(fetch(get_fred, "CPIAUCSL", start) or [])
    cpi = (yoy[1] * 100, yoy[0], "FRED CPIAUCSL") if yoy else None
    add_reading(us, "cpi", "Consumer price inflation (year on year)", cpi, _pct1,
                f"at or above {CAUTION_CPI['US'] * 100:.0f}%", lambda v: v >= CAUTION_CPI["US"] * 100)
    real = (y10[0] - cpi[0], cpi[1], "calculated") if (y10 and cpi) else None
    add_reading(us, "real", "10-year yield minus latest inflation (crude real yield)", real, lambda v: f"{v:+.2f} pts")
    unemp = fetch(get_fred, "UNRATE", start) or []
    rise = rise_from_low(unemp)
    if rise is None:
        add_reading(us, "unemp", "Unemployment rate", None, _pct1)
    else:
        us.append(macro_row("unemp", "Unemployment rate", rise[1],
                            f"{unemp[-1][1]:.1f}% ({rise[1]:+.1f} pts vs its 12-month low)", rise[0], "FRED UNRATE",
                            f"up {CAUTION_UNEMP_RISE:.1f} pts or more from the 12-month low",
                            rise[1] >= CAUTION_UNEMP_RISE))
    add_reading(us, "vix", "VIX (US equity volatility)", latest_of(fetch(get_mkt, "^VIX", "1y"), "Yahoo ^VIX"),
                lambda v: f"{v:.1f}", f"at or above {CAUTION_VIX['US']:.0f}", lambda v: v >= CAUTION_VIX["US"])
    index_rows(us, "spx", "S&P 500", "^GSPC")

    # India: market data is automatic, policy rate / yield / inflation are typed in -----------------------
    ind = []
    index_rows(ind, "nifty", "Nifty 50", "^NSEI")
    add_reading(ind, "ivix", "India VIX (equity volatility)",
                latest_of(fetch(get_mkt, "^INDIAVIX", "1y"), "Yahoo ^INDIAVIX"), lambda v: f"{v:.1f}",
                f"at or above {CAUTION_VIX['IN']:.0f}", lambda v: v >= CAUTION_VIX["IN"])

    def typed(key):
        return None if mc.get(key) is None else (mc[key] * 100, "", "entered by you")

    repo, g10, cpi_in = typed("in_repo"), typed("in_y10"), typed("in_cpi")
    add_reading(ind, "repo", "RBI repo rate", repo, _pct2, missing="not entered")
    add_reading(ind, "g10", "India 10-year government bond yield", g10, _pct2, missing="not entered")
    add_reading(ind, "cpi", "Consumer price inflation (latest, year on year)", cpi_in, _pct1,
                f"at or above {CAUTION_CPI['IN'] * 100:.0f}%", lambda v: v >= CAUTION_CPI["IN"] * 100,
                missing="not entered")
    real_in = (g10[0] - cpi_in[0], "", "calculated") if (g10 and cpi_in) else None
    add_reading(ind, "real", "10-year yield minus latest inflation (crude real yield)", real_in,
                lambda v: f"{v:+.2f} pts", missing="needs the two inputs above")

    return {"us": us, "in": ind, "errors": errors,
            "y10": {"US": y10[0] / 100 if y10 else None, "IN": mc.get("in_y10")},
            "fetched_at": datetime.now(timezone.utc).strftime("%d %b %Y %H:%M UTC")}


# ══════════════════════════════════════════════════════════════════════════════
# 3c. SECTOR AND MARKET CONTEXT  (version 2.1, optional: information only, never part of a score or a label)
# ══════════════════════════════════════════════════════════════════════════════
CTX_TTL = 3 * 60 * 60              # seconds fetched price series stay cached
NEWS_TTL = 30 * 60                 # headlines go stale faster
NEWS_LIMIT = 8
CTX_WINDOWS = (("1M", 21), ("3M", 63), ("6M", 126), ("12M", 252))     # label, trading days
CTX_SLACK_DAYS = 7                 # a fixed span may start or end this many calendar days inside the series

CTX_BENCH = {"US": ("SPY", "S&P 500 fund (SPY)"), "IN": ("^NSEI", "Nifty 50 (^NSEI)")}
# Leaderboard rows are (label, Yahoo symbol). The US rows are the Select Sector SPDR funds, labelled with Yahoo's own
# sector names so that a stock's sector maps straight across. The Indian rows are NSE sector indexes.
CTX_US_BOARD = (
    ("Technology", "XLK"), ("Consumer Cyclical", "XLY"), ("Consumer Defensive", "XLP"), ("Healthcare", "XLV"),
    ("Financial Services", "XLF"), ("Industrials", "XLI"), ("Energy", "XLE"), ("Basic Materials", "XLB"),
    ("Utilities", "XLU"), ("Real Estate", "XLRE"), ("Communication Services", "XLC"),
)
CTX_IN_BOARD = (
    ("Nifty IT", "^CNXIT"), ("Nifty FMCG", "^CNXFMCG"), ("Nifty Pharma", "^CNXPHARMA"), ("Nifty Auto", "^CNXAUTO"),
    ("Nifty Metal", "^CNXMETAL"), ("Nifty Energy", "^CNXENERGY"), ("Nifty Realty", "^CNXREALTY"),
    ("Nifty Infrastructure", "^CNXINFRA"), ("Nifty Financial Services", "^CNXFIN"), ("Nifty Bank", "^NSEBANK"),
)
CTX_IN_PROXY = {                   # Yahoo sector -> (index, caution about how well it fits)
    "Technology": ("^CNXIT", ""),
    "Consumer Defensive": ("^CNXFMCG", ""),
    "Healthcare": ("^CNXPHARMA", ""),
    "Basic Materials": ("^CNXMETAL", "This index covers metals and mining only."),
    "Energy": ("^CNXENERGY", ""),
    "Utilities": ("^CNXENERGY", "A loose fit: this index mixes oil, gas and power companies."),
    "Real Estate": ("^CNXREALTY", ""),
    "Industrials": ("^CNXINFRA", "A loose fit: there is no industrials index, so the infrastructure index is used."),
    "Financial Services": ("^CNXFIN", ""),
}
CTX_TAPE = {                       # defensive and cyclical groups, by symbol (the same split used in the back-test)
    "US": {"defensive": ("XLU", "XLP", "XLV"), "cyclical": ("XLK", "XLY", "XLI", "XLB", "XLE")},
    "IN": {"defensive": ("^CNXFMCG", "^CNXPHARMA"), "cyclical": ("^CNXAUTO", "^CNXMETAL", "^CNXREALTY", "^CNXINFRA")},
}
# Past sell-offs, as (name, earliest peak, latest peak, latest trough). The peak and the trough are then found in the
# market's own closing prices: the highest close in the first range, and the lowest close after it.
CTX_EPISODES = {
    "US": (("Financial crisis", "2007-01-01", "2008-06-30", "2010-01-01"),
           ("Covid crash", "2020-01-01", "2020-03-01", "2020-06-30"),
           ("2022 bear market", "2021-10-01", "2022-03-01", "2023-01-01")),
    "IN": (("2008 crash", "2007-10-01", "2008-06-30", "2009-06-30"),
           ("Covid crash", "2020-01-01", "2020-03-01", "2020-06-30")),
}
NEWS_TOPICS = (                    # topic hints by keyword, only to help the eye scan a list of headlines
    ("Ownership or policy", re.compile(
        r"\bstakes?\b|\bgovernment|\bgovt\b|\bfederal\b|\bsubsid|\btariffs?\b|\bsanction|\bantitrust|\bregulat"
        r"|\bchips act\b|\bnationali[sz]|\bsovereign\b|\bexport (?:controls?|curbs?|bans?)\b", re.I)),
    ("Deal or partnership", re.compile(
        r"\bacquir|\bacquisition|\bmerger|\bmerges?\b|\bmerged\b|\btakeover|\bbuyout|\bspin-?off|\bdivest"
        r"|\bpartnership|\bpartners with\b|\bjoint venture|\binvests?\b|\binvested\b|\binvestments?\b|\bagreement"
        r"|\bcontract", re.I)),
    ("Legal or risk", re.compile(
        r"\blawsuit|\bsues?\b|\bsued\b|\bprobe\b|\binvestigat|\brecalls?\b|\bfraud|\bbankrupt|\bclass action"
        r"|\bsettle|\bfined?\b|\bfines\b|\bdefault", re.I)),
    ("Financing", re.compile(
        r"\bshare sale|\bstock offering|\bpublic offering|\boffering\b|\bdilut|\bbuybacks?\b|\brepurchase"
        r"|\bconvertible|\bdividend", re.I)),
    ("Earnings or guidance", re.compile(
        r"\bearnings|\bguidance|\boutlook|\bforecast|\bquarterly|\bq[1-4]\b|\b(?:first|second|third|fourth)[- ]quarter"
        r"|\bresults\b|\brevenue", re.I)),
    ("Analyst view", re.compile(r"\bupgrades?\b|\bdowngrades?\b|\bprice targets?\b|\binitiates\b|\banalysts?\b", re.I)),
)

CTX_NOTE = (
    "Information only. Nothing on this tab changes the score, the label or the safety gates. In a three-year "
    "back-test on about 50 large US companies, a sector's recent trend did not reliably predict which stocks did "
    "better, and whether defensive or cyclical sectors led was not the same in every year. The sample was small, so "
    "that is not proof either way. Use this tab as background for your own research, not as a signal."
)
CTX_CHECKLIST = (
    "**Who is behind the news** (a government, a strategic partner, an activist, insiders), and have they paid in "
    "cash, signed a binding commitment, or only said something?",
    "**What price did they pay** compared with today's price? A stake bought at a discount is not available to you at "
    "that price.",
    "**What does the company's own filing or exchange announcement say**, compared with the headline?",
    "**Does it change revenue, margins or cash flow** within about two years, or only sentiment?",
    "**How much has the price already moved** since the news? Put the date under Settings (Context tab) to see the move for the "
    "stock, its sector and the market.",
    "**What could go wrong that the news does not cover:** dilution, a guidance cut, a lost customer, a policy reversal?",
    "**Do the pillar scores on the first tab support the story**, or does the story ask you to look past weak numbers?",
    "**How much could you lose if the story is wrong,** and is that an amount you are comfortable with?",
)


@st.cache_data(ttl=CTX_TTL, max_entries=48, show_spinner=False)
def fetch_context_close(symbol: str, period: str) -> list:
    """Daily closes for the context tab, price only (dividends are not added back). Raises, and so is not cached,
    when Yahoo has nothing."""
    return _yahoo_closes(symbol, period)


@st.cache_data(ttl=NEWS_TTL, max_entries=32, show_spinner=False)
def fetch_news(symbol: str) -> list:
    """Raw Yahoo headlines for one ticker. Raises (and so is not cached) when Yahoo cannot be reached."""
    raw = yf.Ticker(symbol).news
    return list(raw) if isinstance(raw, (list, tuple)) else []


def _days_between(a, b):
    """Calendar days from date text a to date text b (negative when b is earlier)."""
    return (datetime.fromisoformat(b) - datetime.fromisoformat(a)).days


def _vs_average(closes, n):
    if len(closes) < n:
        return None
    avg = sum(closes[-n:]) / n
    return closes[-1] / avg - 1 if avg > 0 else None


def window_returns(pts, windows=CTX_WINDOWS):
    """[(date, close)] oldest first -> {label: price return over that many trading days, or None}."""
    closes = [v for _, v in pts or []]
    out = {}
    for label, n in windows:
        base = closes[-1 - n] if len(closes) > n else None
        out[label] = closes[-1] / base - 1 if base is not None and base > 0 else None
    return out


def trend_health(pts):
    """Where the last close sits against its 50- and 200-day averages and its 52-week range. None without data."""
    closes = [v for _, v in pts or []]
    if not closes:
        return None
    year = closes[-252:]
    hi, lo, last = max(year), min(year), closes[-1]
    return {
        "last": last, "as_of": pts[-1][0], "days": len(closes), "full_year": len(closes) >= 252,
        "vs_ma50": _vs_average(closes, 50), "vs_ma200": _vs_average(closes, 200),
        "from_high": last / hi - 1 if hi > 0 else None,
        "range_pos": (last - lo) / (hi - lo) if hi > lo else None,
    }


def ma_state(trend):
    """'above both', 'below both' or 'mixed' for the 50- and 200-day averages; None when either is unknown."""
    if not trend or trend.get("vs_ma50") is None or trend.get("vs_ma200") is None:
        return None
    a, b = trend["vs_ma50"], trend["vs_ma200"]
    return "above both" if a > 0 and b > 0 else "below both" if a < 0 and b < 0 else "mixed"


def span_return(pts, start, end, slack=CTX_SLACK_DAYS):
    """Price return from the first close on or after `start` to the last close on or before `end`. None unless the
    history covers the whole span (a fund or stock that did not exist yet, or a gap in the data)."""
    if not pts or start >= end:
        return None
    if _days_between(start, pts[0][0]) > slack or _days_between(pts[-1][0], end) > slack:
        return None
    seg = [v for d, v in pts if start <= d <= end]
    return seg[-1] / seg[0] - 1 if len(seg) >= 2 and seg[0] > 0 else None


def find_episode(pts, peak_from, peak_to, trough_to, slack=CTX_SLACK_DAYS):
    """The highest close inside [peak_from, peak_to] and the lowest close after it, up to trough_to ->
    (peak date, trough date), or None when the history does not cover the search or has no fall in it."""
    if not pts or _days_between(peak_from, pts[0][0]) > slack or _days_between(pts[-1][0], trough_to) > slack:
        return None
    window = [(d, v) for d, v in pts if peak_from <= d <= peak_to]
    if not window:
        return None
    peak_date, peak_val = max(window, key=lambda t: t[1])
    after = [(d, v) for d, v in pts if peak_date < d <= trough_to]
    if not after:
        return None
    trough_date, trough_val = min(after, key=lambda t: t[1])
    return (peak_date, trough_date) if trough_val < peak_val else None


def since_date(pts, start, slack=CTX_SLACK_DAYS):
    """From the first close on or after `start` to the latest close, with the highest close in between.
    None when the history starts after that date or has no later close."""
    if not pts or _days_between(start, pts[0][0]) > slack:
        return None
    seg = [(d, v) for d, v in pts if d >= start]
    if len(seg) < 2 or seg[0][1] <= 0:
        return None
    first_date, first = seg[0]
    high_date, high = max(seg, key=lambda t: t[1])
    last = seg[-1][1]
    return {"from": first_date, "ret": last / first - 1, "high_date": high_date, "high_ret": high / first - 1,
            "off_high": last / high - 1}


def sector_proxy(m, market, override=""):
    """The fund or index that stands in for this stock's sector -> (symbol or None, label, note)."""
    typed = (override or "").strip().upper()
    if typed:
        return typed, typed, "The comparison fund or index is the symbol you typed."
    sector, industry = str(m.get("sector") or ""), str(m.get("industry") or "").lower()
    if market == "US":
        symbol = dict(CTX_US_BOARD).get(sector)
        if symbol:
            return symbol, f"{sector} ({symbol})", ""
    elif market == "IN":
        symbol, note = CTX_IN_PROXY.get(sector, (None, ""))
        if sector == "Consumer Cyclical" and "auto" in industry:
            symbol, note = "^CNXAUTO", ""
        elif sector == "Financial Services" and "bank" in industry:
            symbol, note = "^NSEBANK", ""
        if symbol:
            label = next((name for name, sym in CTX_IN_BOARD if sym == symbol), symbol)
            return symbol, f"{label} ({symbol})", note
    return None, "", (f"No sector fund or index is mapped to '{sector or 'unknown'}'"
                      + (f" ({m.get('industry')})" if m.get("industry") else "")
                      + ". Type a symbol under Settings (Context tab) to compare against one.")


def _news_date(value):
    try:
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            return datetime.fromtimestamp(value, timezone.utc).strftime("%Y-%m-%d")
        if isinstance(value, str) and value.strip():
            return datetime.fromisoformat(value.strip().replace("Z", "+00:00")).strftime("%Y-%m-%d")
    except (ValueError, OverflowError, OSError):
        pass
    return ""


def _clean_url(url):
    """Only http(s) links, with the characters that could break a markdown link or start LaTeX encoded."""
    url = str(url or "").strip()
    if not url.lower().startswith(("http://", "https://")):
        return ""
    for ch, code in ((" ", "%20"), ("(", "%28"), (")", "%29"), ("[", "%5B"), ("]", "%5D"), ("$", "%24")):
        url = url.replace(ch, code)
    return url


def tag_headline(title):
    """Up to two topic hints for a headline, by keyword. They help the eye scan a list; they are not a reading of
    the news."""
    return [name for name, pattern in NEWS_TOPICS if pattern.search(title or "")][:2]


def parse_news(raw, limit=NEWS_LIMIT):
    """Yahoo headlines, in either the older flat shape or the newer {"content": {...}} shape ->
    [{"title", "publisher", "date", "url", "tags"}], newest first. Anything unreadable is skipped."""
    out, seen = [], set()
    for item in raw or []:
        if not isinstance(item, dict):
            continue
        c = item["content"] if isinstance(item.get("content"), dict) else item
        title = " ".join(str(c.get("title") or "").split())
        if not title or title.lower() in seen:
            continue
        seen.add(title.lower())
        provider = c.get("provider")
        publisher = provider.get("displayName") if isinstance(provider, dict) else c.get("publisher")
        link = ""
        for key in ("canonicalUrl", "clickThroughUrl"):
            v = c.get(key)
            link = link or (v.get("url") if isinstance(v, dict) else "")
        out.append({
            "title": title, "publisher": str(publisher or "").strip(),
            "date": _news_date(c.get("pubDate") or c.get("displayTime") or c.get("providerPublishTime")),
            "url": _clean_url(link or c.get("link")), "tags": tag_headline(title),
        })
    out.sort(key=lambda r: r["date"], reverse=True)       # stable: undated items keep Yahoo's order, after the dated
    return out[:limit]


def ctx_info(snap):
    """Ownership and positioning figures from the Yahoo snapshot (None where Yahoo has none). Fractions, not percent."""
    info = snap.get("info") or {}
    return {
        "insiders": first_num(info, "heldPercentInsiders"), "institutions": first_num(info, "heldPercentInstitutions"),
        "short_float": first_num(info, "shortPercentOfFloat"), "short_days": first_num(info, "shortRatio"),
        "analyst_mean": first_num(info, "recommendationMean"), "analyst_n": first_num(info, "numberOfAnalystOpinions"),
        "target": first_num(info, "targetMeanPrice"),
    }


def _describe(symbol, label, pts):
    if not pts:
        return None
    return {"symbol": symbol, "label": label, "ret": window_returns(pts), "trend": trend_health(pts),
            "as_of": pts[-1][0]}


def _gaps(a, b):
    """{window label: a's return minus b's}, with None where either is missing. Empty when a series is missing."""
    if not a or not b:
        return {}
    return {lab: (None if a["ret"][lab] is None or b["ret"][lab] is None else a["ret"][lab] - b["ret"][lab])
            for lab, _ in CTX_WINDOWS}


def collect_context(m, cfg, get_mkt=None, get_news=None):
    """Everything the context tab shows. Each fetch is separate, so a failure leaves a gap and a line in "errors"
    and never raises. Information only: nothing here feeds a pillar, a gate or the label."""
    get_mkt = get_mkt or fetch_context_close
    get_news = get_news or fetch_news
    errors, notes, memo = [], [], {}

    def series(symbol):
        if symbol not in memo:
            try:
                memo[symbol] = get_mkt(symbol, "max")
            except Exception as exc:  # noqa: BLE001 - one missing series must not hide the others
                errors.append(f"{symbol}: {type(exc).__name__}")
                memo[symbol] = None
        return memo[symbol]

    ticker = str(m.get("ticker") or "")
    market = market_for(m)
    out = {"ticker": ticker, "market": market, "proxy": None, "stock": None, "sector": None, "bench": None, "gaps": {},
           "episodes": [], "board": [], "tape": None, "since": None, "news": None, "info": m.get("ctx_info"),
           "notes": notes, "errors": errors,
           "fetched_at": datetime.now(timezone.utc).strftime("%d %b %Y %H:%M UTC")}

    s_pts = series(ticker) if ticker else None
    out["stock"] = _describe(ticker, f"{m.get('name') or ticker} ({ticker})", s_pts)
    b_pts = p_pts = None
    if market is None:
        notes.append(f"Sector and market comparisons cover US-dollar and Indian-rupee stocks. This one trades in "
                     f"{m.get('currency') or 'an unknown currency'}, so only its own trend, headlines and ownership "
                     "are shown.")
    else:
        bench_symbol, bench_label = CTX_BENCH[market]
        b_pts = series(bench_symbol)
        out["bench"] = _describe(bench_symbol, bench_label, b_pts)
        proxy, proxy_label, note = sector_proxy(m, market, cfg.get("ctx_proxy", ""))
        if note:
            notes.append(note)
        p_pts = series(proxy) if proxy else None
        out["proxy"] = proxy
        out["sector"] = _describe(proxy, proxy_label, p_pts) if proxy else None
        out["gaps"] = {"sector_vs_market": _gaps(out["sector"], out["bench"]),
                       "stock_vs_sector": _gaps(out["stock"], out["sector"]),
                       "stock_vs_market": _gaps(out["stock"], out["bench"])}

        for name, peak_from, peak_to, trough_to in CTX_EPISODES.get(market, ()):
            span = find_episode(b_pts, peak_from, peak_to, trough_to)
            if span is None:
                continue
            row = {"name": name, "start": span[0], "end": span[1], "market": span_return(b_pts, *span),
                   "sector": span_return(p_pts, *span), "stock": span_return(s_pts, *span)}
            row["sector_vs_market"] = (None if row["sector"] is None or row["market"] is None
                                       else row["sector"] - row["market"])
            out["episodes"].append(row)

        if cfg.get("ctx_board", True):
            bench_ret = (out["bench"] or {}).get("ret") or {}
            rows = []
            for label, symbol in (CTX_US_BOARD if market == "US" else CTX_IN_BOARD):
                pts = series(symbol)
                ret = window_returns(pts) if pts else {lab: None for lab, _ in CTX_WINDOWS}
                rel = {lab: (None if ret[lab] is None or bench_ret.get(lab) is None else ret[lab] - bench_ret[lab])
                       for lab, _ in CTX_WINDOWS}
                rows.append({"label": label, "symbol": symbol, "ret": ret, "rel": rel, "is_this": symbol == proxy})
            out["board"] = sorted(rows, key=lambda r: (r["rel"]["3M"] is None, -(r["rel"]["3M"] or 0.0)))
            groups = {}
            for key, symbols in CTX_TAPE[market].items():
                members = [(sym, window_returns(memo[sym])) for sym in symbols if memo.get(sym)]
                avg = {}
                for lab, _ in CTX_WINDOWS:
                    vals = [r[lab] for _, r in members if r[lab] is not None]
                    avg[lab] = sum(vals) / len(vals) if vals else None
                groups[key] = {"avg": avg, "used": len(members), "of": len(symbols)}
            groups["diff"] = {lab: (None if groups["defensive"]["avg"][lab] is None or groups["cyclical"]["avg"][lab] is None
                                    else groups["defensive"]["avg"][lab] - groups["cyclical"]["avg"][lab])
                              for lab, _ in CTX_WINDOWS}
            out["tape"] = groups

    typed_day = str(cfg.get("ctx_date") or "").strip()
    if typed_day:
        try:
            day = datetime.strptime(typed_day, "%Y-%m-%d").date().isoformat()     # '2026-1-1' becomes '2026-01-01'
        except ValueError:
            notes.append(f"Could not read the catalyst date '{typed_day}'. Use the form YYYY-MM-DD, for example "
                         "2025-08-22.")
        else:
            since = {"date": day, "stock": since_date(s_pts, day), "sector": since_date(p_pts, day),
                     "bench": since_date(b_pts, day)}
            if since["stock"] is None:
                notes.append(f"Not enough price history to measure from {day}: the stock's history has to start by "
                             "then and include at least one later close.")
            else:
                out["since"] = since

    ends = [d["as_of"] for d in (out["stock"], out["sector"], out["bench"]) if d]
    if len(ends) > 1 and _days_between(min(ends), max(ends)) > 5:
        notes.append("The price series end on different dates (see the As of column), so comparisons between them "
                     "are approximate.")

    try:
        out["news"] = parse_news(get_news(ticker)) if ticker else None
    except Exception as exc:  # noqa: BLE001 - headlines are an extra
        errors.append(f"headlines: {type(exc).__name__}")
    return out


def ctx_glance(ctx):
    """A few plain sentences that restate the numbers on the tab. Descriptive: no verdict, no signal."""
    lines = []

    def ahead(gaps, subject, other):
        known = [(lab, v) for lab, v in (gaps or {}).items() if v is not None]
        if known:
            won = [lab for lab, v in known if v > 0]
            lines.append(f"{subject} is ahead of {other} over {len(won)} of {len(known)} periods"
                         + (f" ({', '.join(won)})." if won else "."))

    def state(subject, trend):
        s = ma_state(trend)
        if s == "mixed":
            lines.append(f"{subject} is above one of its 50-day and 200-day averages and below the other.")
        elif s:
            lines.append(f"{subject} is {s} its 50-day and 200-day averages.")

    g = ctx.get("gaps") or {}
    ahead(g.get("sector_vs_market"), "The sector", "the market")
    ahead(g.get("stock_vs_sector"), "The stock", "its sector")
    state("The sector", (ctx.get("sector") or {}).get("trend"))
    state("The stock", (ctx.get("stock") or {}).get("trend"))
    t = (ctx.get("stock") or {}).get("trend")
    if t and t.get("from_high") is not None:
        lines.append(f"The stock is {abs(t['from_high']) * 100:.1f}% below its 52-week high."
                     if t["from_high"] < -0.0005 else "The stock is at its 52-week high.")
    return lines


# ══════════════════════════════════════════════════════════════════════════════
# 3d. CAPITAL ALLOCATION AND COMPANY FILINGS  (version 2.2, optional: information only, never part of a score or a label)
# ══════════════════════════════════════════════════════════════════════════════
ALLOC_YEARS = 4                    # annual periods shown, newest first
ALLOC_GAP_DAYS = (300, 430)        # two period ends count as consecutive years when this many days apart
ALLOC_SPLIT_JUMP = 0.35            # a share count that moves more than this in a year is read as a split (as in pillar 4.2)
ALLOC_ROWS = (                     # key, label, how the figure is shown
    ("asset_growth", "Total assets: change on the year before", "chg"),
    ("capex_to_da", "Capital spending ÷ depreciation and amortisation", "x"),
    ("capex_to_ocf", "Capital spending ÷ operating cash flow", "pct"),
    ("acq_to_ocf", "Cash paid for acquisitions ÷ operating cash flow", "pct"),
    ("goodwill_share", "Goodwill ÷ total assets", "pct"),
    ("debt_change", "Total debt: change on the year before", "chg"),
    ("share_change", "Shares outstanding: change on the year before", "chg"),
    ("stock_to_ocf", "Cash raised by issuing shares ÷ operating cash flow", "pct"),
)
ALLOC_HELP = (
    "**Total assets, change:** this year's total assets against last year's. A large rise usually means the company "
    "has expanded, bought something or raised money.",
    "**Capital spending ÷ depreciation and amortisation:** above 1x means the company is spending more on equipment "
    "and buildings than it is writing off each year, which is what expansion looks like in the accounts.",
    "**Capital spending ÷ operating cash flow:** the share of the cash the business generates that goes back into it.",
    "**Cash paid for acquisitions ÷ operating cash flow:** cash deals only. A deal paid for in shares never shows up "
    "in cash flow; it shows up in goodwill, total assets and the share count instead.",
    "**Goodwill ÷ total assets:** goodwill is what was paid for acquired businesses above the value of their assets. "
    "It can be written down later if a deal disappoints (the 8-K item for that is 2.06, material impairments).",
    "**Total debt and shares outstanding, change; cash raised by issuing shares:** how the growth was paid for. The "
    "share-issuing figure includes shares issued to employees. A share count that moves more than 35% in a year is "
    "read as a stock split and left out.",
)
ALLOC_RESEARCH = (
    "Why these figures are shown and not scored: studies of US companies found that, on average, firms that sharply "
    "raised capital spending or grew their assets quickly went on to earn weaker returns (Titman, Wei and Xie, 2004; "
    "Cooper, Gulen and Schill, 2008, a result a later critique questions), and that acquirers paying in shares "
    "lagged while cash tender offers did better (Loughran and Vijh, 1997). Those are averages from older samples, "
    "published patterns have tended to weaken once they became known (McLean and Pontiff, 2016), and none of it says "
    "anything about this particular company."
)


def _iso_day(d):
    """A statement's period-end label as 'YYYY-MM-DD', or '' when it is not a date."""
    try:
        return pd.Timestamp(d).strftime("%Y-%m-%d")
    except Exception:  # noqa: BLE001 - an unreadable column label is simply left out
        return ""


def _by_day(df, *labels):
    """{period end: value} for the first statement row found, dropping any column that is not a date."""
    out = {}
    for d, v in stmt_series(df, *labels):
        day = _iso_day(d)
        if day:
            out[day] = v
    return out


def _year_before(days, d):
    """The period end about a year before d, or None. A missing year is never bridged, so a gap gives no figure."""
    earlier = [x for x in days if x < d]
    if not earlier:
        return None
    p = max(earlier)
    return p if ALLOC_GAP_DAYS[0] <= _days_between(p, d) <= ALLOC_GAP_DAYS[1] else None


def _change(series, d):
    """Change from the year before to d as a fraction, for positive values only (None otherwise)."""
    if d not in series:
        return None
    p = _year_before(sorted(series), d)
    if p is None:
        return None
    a, b = series[p], series[d]
    return b / a - 1 if a > 0 and b > 0 else None


def _ratio(top, bottom, d):
    a, b = top.get(d), bottom.get(d)
    return a / b if a is not None and b is not None and b > 0 else None


def capital_allocation(snap):
    """Capital-allocation figures from the annual statements already in the snapshot, newest year first. Information
    only. Every figure is None where the statements do not give it; nothing is estimated."""
    bal, cf, inc = snap.get("balance"), snap.get("cashflow"), snap.get("income")
    assets, goodwill, debt = _by_day(bal, "Total Assets"), _by_day(bal, "Goodwill"), _by_day(bal, "Total Debt")
    shares = _by_day(bal, "Ordinary Shares Number", "Share Issued")
    ocf = _by_day(cf, "Operating Cash Flow", "Cash Flow From Continuing Operating Activities")
    capex = {d: abs(v) for d, v in _by_day(cf, "Capital Expenditure").items()}
    da = (_by_day(cf, "Depreciation And Amortization", "Depreciation Amortization Depletion")
          or _by_day(inc, "Reconciled Depreciation"))
    issued = {d: v for d, v in _by_day(cf, "Issuance Of Capital Stock", "Common Stock Issuance").items() if v >= 0}
    bought = _by_day(cf, "Purchase Of Business")
    net_only = False
    if bought:
        acq = {d: abs(v) for d, v in bought.items()}
    else:                          # fall back to the net line: only a year with a net purchase gives a known amount
        net = _by_day(cf, "Net Business Purchase And Sale")
        acq = {d: abs(v) for d, v in net.items() if v <= 0}
        net_only = bool(net)

    pool = sorted(set(assets) | set(goodwill) | set(debt) | set(shares) | set(ocf) | set(capex) | set(da) | set(acq))
    dates = pool[-ALLOC_YEARS:][::-1]
    values = {key: {} for key, _, _ in ALLOC_ROWS}
    split_seen = False
    for d in dates:
        values["asset_growth"][d] = _change(assets, d)
        values["capex_to_da"][d] = _ratio(capex, da, d)
        values["capex_to_ocf"][d] = _ratio(capex, ocf, d)
        values["acq_to_ocf"][d] = _ratio(acq, ocf, d)
        values["goodwill_share"][d] = _ratio(goodwill, assets, d)
        values["debt_change"][d] = _change(debt, d)
        move = _change(shares, d)
        if move is not None and abs(move) > ALLOC_SPLIT_JUMP:
            move, split_seen = None, True
        values["share_change"][d] = move
        values["stock_to_ocf"][d] = _ratio(issued, ocf, d)

    acq3 = None                    # cash paid for acquisitions over the latest three consecutive years
    last3 = dates[:3]
    if (len(last3) == 3 and all(d in acq and d in ocf for d in last3)
            and all(_year_before(pool, last3[i]) == last3[i + 1] for i in range(2))):
        cash = sum(ocf[d] for d in last3)
        if cash > 0:
            acq3 = {"years": 3, "ratio": sum(acq[d] for d in last3) / cash}

    notes = []
    if not dates:
        notes.append("Yahoo returned no annual statements for this company, so none of these figures can be worked out.")
    else:
        if not acq:
            notes.append("Yahoo has no acquisitions line for this company, so cash paid for acquisitions is not shown. A "
                         "deal paid for in shares never appears there: look at goodwill and the share count.")
        elif net_only:
            notes.append("Only a net figure for business purchases and sales was available, so a year with a net sale "
                         "shows n/a.")
        if any(d in ocf and ocf[d] <= 0 for d in dates):
            notes.append("In a year when operating cash flow was zero or negative, the figures that divide by it show n/a.")
        if split_seen:
            notes.append("A share count that moved by more than 35% in one year was read as a stock split and left out.")
        if not goodwill:
            notes.append("n/a for goodwill means Yahoo shows no goodwill line, which can simply mean the company has none.")
    out = {"dates": dates, "values": values, "acq3": acq3, "notes": notes}
    out["glance"] = alloc_glance(out)
    return out


def alloc_glance(a):
    """A few plain sentences that restate the figures. Descriptive: no verdict, no signal."""
    lines, dates, vals = [], a.get("dates") or [], a.get("values") or {}
    if not dates:
        return lines
    d0 = dates[0]
    growth = vals["asset_growth"].get(d0)
    if growth is not None:
        lines.append(f"Total assets {'grew' if growth >= 0 else 'shrank'} {abs(growth) * 100:.1f}% in the year to {d0}.")
    spend = vals["capex_to_da"].get(d0)
    if spend is not None:
        lines.append(f"Capital spending was {spend:.1f} times depreciation and amortisation in the year to {d0}.")
    if a.get("acq3"):
        lines.append(f"Cash paid for acquisitions over the last {a['acq3']['years']} years came to "
                     f"{a['acq3']['ratio'] * 100:.0f}% of operating cash flow over the same years.")
    share = vals["goodwill_share"].get(d0)
    if share is not None:
        before = vals["goodwill_share"].get(dates[1]) if len(dates) > 1 else None
        lines.append(f"Goodwill is {share * 100:.0f}% of total assets"
                     + (f" (against {before * 100:.0f}% a year earlier)." if before is not None else "."))
    move = vals["share_change"].get(d0)
    if move is not None:
        pct = round(move * 100, 1)
        lines.append("The share count was unchanged to one decimal place in the year to " + d0 + "." if pct == 0 else
                     f"The share count {'rose' if pct > 0 else 'fell'} {abs(pct):.1f}% in the year to {d0}.")
    return lines


# ---- company filings (SEC EDGAR) ------------------------------------------------------------------------------
SEC_AGENT = "AntiFragileStockScreener"
SEC_TIMEOUT = 20                   # seconds to wait for the SEC before giving up
SEC_PAUSE = 0.12                   # seconds between live requests (the SEC allows far more; this is only politeness)
SEC_JSON_LIMIT = 15_000_000        # bytes: refuse an answer bigger than this
SEC_TEXT_LIMIT = 3_000_000
SEC_TEXT_CHARS = 400_000           # how much of a filing is read when its item codes are taken from the text
SEC_TICKERS_TTL = 24 * 60 * 60
SEC_FILINGS_TTL = 60 * 60
SEC_TEXT_TTL = 24 * 60 * 60
SEC_TICKERS_URL = "https://www.sec.gov/files/company_tickers.json"
SEC_SUBMISSIONS_URL = "https://data.sec.gov/submissions/CIK{cik:010d}.json"
SEC_ARCHIVE_URL = "https://www.sec.gov/Archives/edgar/data/{cik}/{acc}/{doc}"
SEC_BROWSE_URL = "https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK={cik:010d}&type=8-K&dateb=&owner=include&count=40"
FILING_FORMS = ("8-K", "8-K/A", "6-K")
FILINGS_WINDOW_DAYS = 365          # the list starts this far back, or at the catalyst date if that is earlier
FILINGS_MAX_WINDOW_DAYS = 1100
FILINGS_LIST_ROWS = 40
FILINGS_TEXT_READS = 10            # filings whose text is opened to find item codes the SEC's list did not give
FILINGS_SHOWN_FIRST = 12

# Item names follow the headings of Form 8-K (checked against the Wikipedia list of items). A code that is not in this
# table is shown as "not described in this app".
FILING_ITEMS = {
    "1.01": ("Entry into a material definitive agreement", "Deals and agreements"),
    "1.02": ("Termination of a material definitive agreement", "Deals and agreements"),
    "1.03": ("Bankruptcy or receivership", "Distress and listing"),
    "2.01": ("Completion of an acquisition or disposition of assets", "Deals and agreements"),
    "2.02": ("Results of operations and financial condition", "Results"),
    "2.03": ("Creation of a direct financial obligation or an off-balance-sheet obligation", "Financing"),
    "2.04": ("Triggering events that accelerate or increase a financial obligation", "Distress and listing"),
    "2.05": ("Costs associated with exit or disposal activities", "Restructuring and write-downs"),
    "2.06": ("Material impairments", "Restructuring and write-downs"),
    "3.01": ("Notice of delisting or failure to meet a listing rule; transfer of listing", "Distress and listing"),
    "3.02": ("Unregistered sales of equity securities", "Financing"),
    "3.03": ("Material modification to the rights of security holders", "Financing"),
    "4.01": ("Change in the company's certifying accountant", "Accounting and audit"),
    "4.02": ("Non-reliance on previously issued financial statements", "Accounting and audit"),
    "5.01": ("Change in control of the company", "Control and people"),
    "5.02": ("Departure or appointment of directors or certain officers", "Control and people"),
    "5.03": ("Amendments to articles or bylaws; change in fiscal year", "Control and people"),
    "7.01": ("Regulation FD disclosure", "Announcements and other"),
    "8.01": ("Other events", "Announcements and other"),
    "9.01": ("Financial statements and exhibits", "Exhibits"),
}
FILING_READ_FIRST = ("1.03", "2.04", "2.06", "3.01", "4.01", "4.02")     # the app's own shortlist, not a verdict

# Version 2.6: the Filing notes strip at the top of a US result. It points at filings and never grades them. The read-first
# items above count when they were filed anywhere in the filings window; the two items below count only when recent.
NOTE_RECENT_DAYS = {"5.02": 90, "2.03": 180}          # item -> how many days back it still counts
NOTE_ORDER = ("4.02", "1.03", "3.01", "2.04", "4.01", "2.06", "5.02", "2.03")      # tie-break for notes of the same date
NOTE_TEXT = {                                          # item -> (short title, what it is and what to look for)
    "4.02": ("Past accounts should not be relied on",
             "Item 4.02 is filed when the company, its board or its auditor concludes that financial statements it has "
             "already published should no longer be relied on, which usually leads to a restatement. Open the filing to "
             "see which periods are affected and why."),
    "1.03": ("Bankruptcy or receivership",
             "Item 1.03 is filed when the company, or a court, starts a bankruptcy or receivership process. Open the "
             "filing for the court, the date and what the company says happens next."),
    "3.01": ("Listing notice",
             "Item 3.01 is filed when the exchange tells the company that it no longer meets a listing rule, or when "
             "the company moves or ends its listing. Open the filing to see which rule and how long the company has "
             "to put it right."),
    "2.04": ("Debt terms triggered",
             "Item 2.04 is filed when an event, such as a missed payment or a broken loan condition, lets lenders ask "
             "for repayment sooner or raises what is owed. Open the filing for the amounts and what the company plans "
             "to do."),
    "4.01": ("Change of auditor",
             "Item 4.01 is filed when the company's auditor resigns, is dismissed or is replaced. The filing has to say "
             "whether there were disagreements or reportable events with the old auditor, so read that part."),
    "2.06": ("Material impairment",
             "Item 2.06 is filed when the company concludes that an asset, such as goodwill, a plant or an investment, "
             "is worth materially less than its book value and will be written down. It can mean that a deal or a "
             "business did not work out as planned. Open the filing for the amount and the asset."),
    "5.02": ("Director or officer change",
             "Item 5.02 covers directors and senior officers, such as the chief executive or chief financial officer, "
             "leaving, being appointed or changing their terms. Open the filing to see who it is and whether a reason "
             "is given."),
    "2.03": ("New financial obligation",
             "Item 2.03 covers new borrowing, a credit line, or an obligation outside the balance sheet, such as a "
             "guarantee. Most are routine borrowing. Open the filing for the size, the terms and what it is for."),
}
_ITEM_CODE = re.compile(r"\b[1-9]\.[0-9]{2}\b")
_ITEM_HEADING = re.compile(r"(?im)^[ \t]*item[ \t]+([1-9]\.[0-9]{2})\b")


def plain(text):
    """Text that came from outside the app (a company name), made safe to show in markdown."""
    text = re.sub(r"(?i)\b(?:https?|ftp)://\S*|\bwww\.\S*", " ", str(text or ""))
    return " ".join(re.sub(r"[\\`*_{}\[\]()<>#+!|~$@]", " ", text).split())


def _clean_day(text):
    """'2026-1-5' -> '2026-01-05'; None when it is not a date."""
    try:
        return datetime.strptime(str(text).strip(), "%Y-%m-%d").strftime("%Y-%m-%d")
    except ValueError:
        return None


def _add_days(day, n):
    return (datetime.strptime(day, "%Y-%m-%d") + timedelta(days=n)).strftime("%Y-%m-%d")


def valid_contact(text):
    """A plain email address: the SEC wants a way to reach whoever is sending automated requests."""
    return bool(re.fullmatch(r"[A-Za-z0-9._%+\-]{1,64}@[A-Za-z0-9.\-]{1,200}\.[A-Za-z]{2,24}", text or ""))


def sec_contact(cfg):
    """The contact email typed under Settings, else SEC_CONTACT from the app's secrets, else ''."""
    typed = str(cfg.get("sec_contact") or "").strip()
    if typed:
        return typed
    try:
        return str(st.secrets.get("SEC_CONTACT", "") or "").strip()
    except Exception:  # noqa: BLE001 - no secrets file is the normal case
        return ""


def _sec_error(exc):
    code = getattr(exc, "code", None)
    return type(exc).__name__ + (f" (HTTP {code})" if isinstance(code, int) and not isinstance(code, bool) else "")


def _sec_get(url, contact, limit):
    """One polite request to the SEC. The SEC asks automated requests to say who is sending them."""
    if not url.startswith(("https://www.sec.gov/", "https://data.sec.gov/")):
        raise ValueError("not an SEC address")
    request = urllib.request.Request(url, headers={"User-Agent": f"{SEC_AGENT} {contact}", "Accept-Encoding": "identity"})
    time.sleep(SEC_PAUSE)
    with urllib.request.urlopen(request, timeout=SEC_TIMEOUT) as response:
        body = response.read(limit + 1)
    if len(body) > limit:
        raise DataError("The SEC sent more data than expected.")
    return body


@st.cache_data(ttl=SEC_TICKERS_TTL, max_entries=2, show_spinner=False)
def fetch_sec_tickers(_contact: str) -> dict:
    """The SEC's list of tickers and company numbers. Raises (and so is not cached) when the SEC cannot be reached."""
    return json.loads(_sec_get(SEC_TICKERS_URL, _contact, SEC_JSON_LIMIT).decode("utf-8"))


@st.cache_data(ttl=SEC_FILINGS_TTL, max_entries=32, show_spinner=False)
def fetch_sec_submissions(cik: int, _contact: str) -> dict:
    """One company's filing list from the SEC. Raises (and so is not cached) on any problem."""
    return json.loads(_sec_get(SEC_SUBMISSIONS_URL.format(cik=int(cik)), _contact, SEC_JSON_LIMIT).decode("utf-8"))


@st.cache_data(ttl=SEC_TEXT_TTL, max_entries=64, show_spinner=False)
def fetch_sec_text(url: str, _contact: str) -> str:
    """The text of one filing document. Only addresses under the SEC's filing archive are accepted."""
    if not url.startswith("https://www.sec.gov/Archives/edgar/data/"):
        raise ValueError("not a filing address")
    return _sec_get(url, _contact, SEC_TEXT_LIMIT).decode("utf-8", errors="replace")


def sec_find_company(table, ticker):
    """(company number, name) for a ticker in the SEC's company list, or None. Class-share tickers are tried both as
    BRK.B and as BRK-B."""
    rows = table.values() if isinstance(table, dict) else table if isinstance(table, list) else ()
    exact = str(ticker or "").strip().upper()
    found = {}
    for r in rows:
        if not isinstance(r, dict):
            continue
        t = str(r.get("ticker") or "").strip().upper()
        raw = r.get("cik_str", r.get("cik"))
        if not t or isinstance(raw, bool):
            continue
        try:
            cik = int(raw)
        except (TypeError, ValueError, OverflowError):
            continue
        if cik > 0 and t not in found:
            found[t] = (cik, plain(r.get("title"))[:80])
    return found.get(exact) or found.get(exact.replace(".", "-"))


def parse_item_codes(value):
    """'2.02,9.01' (or a list of such text) -> ['2.02', '9.01'], each code once, in the order given."""
    text = " ".join(str(x) for x in value) if isinstance(value, (list, tuple)) else str(value or "")
    out = []
    for code in _ITEM_CODE.findall(text):
        if code not in out:
            out.append(code)
    return out


def filing_url(cik, accession, doc):
    """Link to a filing document, built only from checked pieces (None when any piece looks wrong)."""
    if not (isinstance(accession, str) and re.fullmatch(r"[0-9]{10}-[0-9]{2}-[0-9]{6}", accession)):
        return None
    if not (isinstance(doc, str) and re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.\-]{0,120}", doc)):
        return None
    return SEC_ARCHIVE_URL.format(cik=int(cik), acc=accession.replace("-", ""), doc=doc)


def sec_filing_rows(raw, cik=None):
    """The SEC's filing list for one company -> (event filings newest first, earliest filing date of any kind, name).
    An event filing is a Form 8-K, 8-K/A or 6-K. Item codes come from the list when it gives them (items is None when
    it does not). Anything unreadable is skipped, never raised."""
    if not isinstance(raw, dict):
        return [], None, ""
    name = plain(raw.get("name"))[:80]
    filings = raw.get("filings")
    recent = filings.get("recent") if isinstance(filings, dict) else None
    if not isinstance(recent, dict):
        return [], None, name
    forms, days = recent.get("form"), recent.get("filingDate")
    if not isinstance(forms, list) or not isinstance(days, list):
        return [], None, name
    n = min(len(forms), len(days))

    def column(key):
        col = recent.get(key)
        return col if isinstance(col, list) and len(col) >= n else None

    items_col, acc_col, doc_col = column("items"), column("accessionNumber"), column("primaryDocument")
    rows, earliest = [], None
    for i in range(n):
        day = _clean_day(days[i])
        if day is None:
            continue
        if earliest is None or day < earliest:
            earliest = day
        form = str(forms[i] or "").strip().upper()
        if form not in FILING_FORMS:
            continue
        codes = parse_item_codes(items_col[i]) if items_col is not None and form.startswith("8-K") else []
        rows.append({
            "date": day, "form": form, "items": (codes or None) if form.startswith("8-K") else [],
            "items_from": "feed" if codes else None,
            "url": filing_url(cik, acc_col[i] if acc_col is not None else None, doc_col[i] if doc_col is not None else None)
            if cik else None,
        })
    rows.sort(key=lambda r: r["date"], reverse=True)         # stable: filings on one day keep the SEC's order
    return rows, earliest, name


def items_from_text(document):
    """Item codes read from the text of an 8-K, taken from lines that start with 'Item x.xx' (a best-effort reading)."""
    text = str(document or "")[:SEC_TEXT_CHARS]
    text = re.sub(r"(?i)<\s*(?:br|/p|/div|/tr|/li|/h[1-6]|/table)\b[^<>]{0,200}>", "\n", text)
    text = re.sub(r"<[^<>]{0,2000}>", " ", text)
    text = html_lib.unescape(text).replace("\xa0", " ")
    out = []
    for code in _ITEM_HEADING.findall(text):
        if code not in out:
            out.append(code)
    return out


def collect_filings(m, cfg, get_tickers=None, get_submissions=None, get_text=None, today=None):
    """Recent SEC event filings for a US-listed company. Information only. Never raises: each fetch is separate, and a
    failure becomes a status or a line in "errors". Nothing is fetched until a contact email has been given."""
    now = datetime.now(timezone.utc)
    ticker = str(m.get("ticker") or "").strip().upper()
    out = {"status": "ok", "ticker": ticker, "cik": None, "name": "", "rows": [], "counts": [], "forms": {},
           "window_start": None, "coverage_start": None, "short_coverage": False, "catalyst": None, "browse_url": None,
           "text_read": 0, "text_unread": 0, "n_window": 0, "n_after": 0, "notes": [], "errors": [],
           "note_hits": [], "today": None, "fetched_at": now.strftime("%d %b %Y %H:%M UTC")}
    errors = out["errors"]
    if not ticker or filings_market(m) != "US":
        out["status"] = "not_us"
        return out
    contact = sec_contact(cfg)
    if not contact:
        out["status"] = "needs_contact"
        return out
    if not valid_contact(contact):
        out["status"] = "bad_contact"
        return out
    get_tickers = get_tickers or (lambda: fetch_sec_tickers(contact))
    get_submissions = get_submissions or (lambda cik: fetch_sec_submissions(cik, contact))
    get_text = get_text or (lambda url: fetch_sec_text(url, contact))

    try:
        found = sec_find_company(get_tickers(), ticker)
    except Exception as exc:  # noqa: BLE001 - the SEC being down must not touch the rest of the tab
        errors.append(f"SEC company list: {_sec_error(exc)}")
        out["status"] = "error"
        return out
    if found is None:
        out["status"] = "not_found"
        return out
    cik, title = found
    out["cik"], out["name"], out["browse_url"] = cik, title, SEC_BROWSE_URL.format(cik=cik)
    try:
        raw = get_submissions(cik)
    except Exception as exc:  # noqa: BLE001
        errors.append(f"SEC filing list: {_sec_error(exc)}")
        out["status"] = "error"
        return out
    rows, earliest, name = sec_filing_rows(raw, cik)
    if name and not out["name"]:
        out["name"] = name

    today_iso = _clean_day(today) if today else None
    today_iso = today_iso or now.strftime("%Y-%m-%d")
    out["today"] = today_iso
    start = _add_days(today_iso, -FILINGS_WINDOW_DAYS)
    catalyst = _clean_day(cfg.get("ctx_date")) if str(cfg.get("ctx_date") or "").strip() else None
    if catalyst:
        out["catalyst"] = catalyst
        if catalyst < start:
            start = max(catalyst, _add_days(today_iso, -FILINGS_MAX_WINDOW_DAYS))
    window = [r for r in rows if r["date"] >= start]
    out["window_start"], out["coverage_start"] = start, earliest
    out["short_coverage"] = earliest is not None and earliest > start

    reads, failed, last_exc = 0, 0, None
    for r in window:                                         # item codes the SEC's list did not give: read the filing
        if r["form"].startswith("8-K") and r["items"] is None:
            if not r["url"] or reads >= FILINGS_TEXT_READS:
                out["text_unread"] += 1
                continue
            reads += 1
            try:
                codes = items_from_text(get_text(r["url"]))
            except Exception as exc:  # noqa: BLE001
                failed, last_exc = failed + 1, exc
                out["text_unread"] += 1
                continue
            if codes:
                r["items"], r["items_from"] = codes, "text"
                out["text_read"] += 1
            else:
                out["text_unread"] += 1
    if failed:
        errors.append(f"SEC filing text: {_sec_error(last_exc)} ({failed} filing{'s' if failed != 1 else ''})")

    counts, forms, hits = {}, {}, []
    for r in window:
        forms[r["form"]] = forms.get(r["form"], 0) + 1
        if r["form"] == "8-K":                               # an amendment repeats an earlier event, so it is not counted
            for code in r["items"] or ():
                if code != "9.01":
                    c = counts.setdefault(code, {"code": code, "n": 0, "latest": r["date"]})
                    c["n"] += 1
                    c["latest"] = max(c["latest"], r["date"])
                    if code in NOTE_TEXT:                    # the Filing notes strip needs the date and link of each one
                        hits.append({"code": code, "date": r["date"], "url": r["url"]})
    out["counts"] = sorted(counts.values(), key=lambda c: (-c["n"], c["code"]))
    out["forms"] = forms
    out["note_hits"] = hits
    out["rows"] = [{**r, "after": bool(catalyst and r["date"] >= catalyst)} for r in window[:FILINGS_LIST_ROWS]]
    out["n_window"] = len(window)
    out["n_after"] = sum(1 for r in window if catalyst and r["date"] >= catalyst)
    return out


def filings_glance(fl):
    """A few plain sentences that restate the list. Descriptive: no verdict, no signal."""
    lines = []
    if fl.get("status") != "ok":
        return lines
    start, forms = fl["window_start"], fl.get("forms") or {}
    n8, n6, na = forms.get("8-K", 0), forms.get("6-K", 0), forms.get("8-K/A", 0)
    if n8:
        lines.append(f"{n8} Form 8-K report{'s' if n8 != 1 else ''} filed since {start}"
                     + (f", plus {na} amendment{'s' if na != 1 else ''}." if na else "."))
    elif na:
        lines.append(f"{na} Form 8-K amendment{'s' if na != 1 else ''} filed since {start}.")
    if n6:
        lines.append(f"{n6} Form 6-K report{'s' if n6 != 1 else ''} filed since {start}. Foreign companies file these "
                     "instead of 8-Ks, and they carry no item codes.")
    top = [c for c in fl["counts"] if c["code"] != "2.02" and c["n"] >= 2][:3]      # results come every quarter: left out
    if top:
        lines.append("Item types that came up more than once: " + "; ".join(
            f"{c['code']} {FILING_ITEMS.get(c['code'], ('not described here',))[0].lower()} ({c['n']})" for c in top) + ".")
    first = [c for c in fl["counts"] if c["code"] in FILING_READ_FIRST]
    if first:
        lines.append("Item types on the app's read-first list that were filed in this period: " + "; ".join(
            f"{c['code']} {FILING_ITEMS[c['code']][0].lower()} (latest {c['latest']})" for c in first) + ".")
    if fl.get("catalyst"):
        n = fl.get("n_after") or 0
        lines.append(f"{n} filing{'s' if n != 1 else ''} listed since your date ({fl['catalyst']})." if n
                     else f"No filings are listed since your date ({fl['catalyst']}).")
    return lines


def filing_notes(fl, today=None):
    """What the Filing notes strip lists, from the hits collect_filings kept. Two groups: the app's read-first items (any
    filed inside the filings window) and the recent-only items (officer or director changes, new obligations). Newest
    first inside a group. It restates the list and grades nothing. Never raises, whatever it is given."""
    if not isinstance(fl, dict) or fl.get("status") != "ok":
        return []
    try:
        return _filing_notes(fl, today)
    except Exception:  # noqa: BLE001 - an extra: odd input gives no notes, and never stops the screen
        return []


def _filing_notes(fl, today):
    day = ((_clean_day(today) if today else None) or _clean_day(fl.get("today"))
           or datetime.now(timezone.utc).strftime("%Y-%m-%d"))
    hits = fl.get("note_hits")
    found = {}
    for hit in hits if isinstance(hits, list) else []:
        if not isinstance(hit, dict):
            continue
        code, when = hit.get("code"), _clean_day(hit.get("date"))
        if not isinstance(code, str) or code not in NOTE_TEXT or when is None:
            continue
        back = NOTE_RECENT_DAYS.get(code)
        if back is not None and when < _add_days(day, -back):
            continue
        g = found.setdefault(code, {"code": code, "n": 0, "latest": when, "url": hit.get("url")})
        g["n"] += 1
        if when > g["latest"]:
            g["latest"], g["url"] = when, hit.get("url")
    notes = []
    for g in found.values():
        back = NOTE_RECENT_DAYS.get(g["code"])
        title, why = NOTE_TEXT[g["code"]]
        notes.append({**g, "tier": "first" if back is None else "look", "back": back, "title": title, "why": why})
    notes.sort(key=lambda n: (n["tier"] != "first", -datetime.strptime(n["latest"], "%Y-%m-%d").toordinal(),
                              NOTE_ORDER.index(n["code"])))
    return notes


# ══════════════════════════════════════════════════════════════════════════════
# 3e. BEYOND THE BALANCE SHEET  (version 2.10: what the statements do not say on their face; information only)
# ══════════════════════════════════════════════════════════════════════════════
# Nine checks worked out from the annual statements already in the snapshot (nothing new is fetched). Each ends in one of three
# states: "look" (worth a closer look), "ok" (nothing unusual) or "na" (cannot be checked, because Yahoo has no figure for it).
# A figure that is missing is never filled in. The cut-offs are rules of thumb that nobody has calibrated, and nothing here
# reaches a pillar, a score, a label, a gate, a valuation or an entry price. Debt due within a year and interest cover are
# already on the Stress tests tab, so they are not repeated.
RISK_YEARS = 3                     # annual periods one check looks at, newest first (Yahoo holds about four)
RISK_CASH_LATEST = 0.6             # cash from operations under this many times profit in the latest year ...
RISK_CASH_LOOK = 0.8               # ... or under this many times over the years shown (when there are two or more)
RISK_PACE_GAP = 0.15               # receivables, stock or payables growing this far ahead of sales or of the cost of goods sold
RISK_DAYS_RISE = 10                # ... or their "days" figure rising in each of the last two years and by this many days in all
RISK_PACE_MIN_DAYS = 15            # a days figure under this is too small for either rule to mean much
RISK_INTANG_ASSETS = 0.30          # goodwill and other intangibles over this share of total assets ...
RISK_INTANG_EQUITY = 0.50          # ... or over this share of shareholders' equity (or tangible book value below zero)
RISK_ONEOFF = 0.10                 # reported profit this far from Yahoo's normalised profit
RISK_TAX_LOW = 0.10                # an effective tax rate under this
RISK_SBC_OCF = 0.15                # share-based pay over this share of cash from operations
RISK_CLAIMS = 0.10                 # minority interest and preferred shares over this share of total equity
RISK_CHECKS = (                    # key, the question the row asks (the order of the checks)
    ("cash", "Is the profit turning into cash?"),
    ("receivables", "Are customers paying more slowly?"),
    ("inventory", "Is stock piling up?"),
    ("payables", "Is the company leaning on its suppliers?"),
    ("intangibles", "How much of the assets is goodwill and other intangibles?"),
    ("oneoffs", "Is part of the profit a one-off?"),
    ("tax", "Is a low tax bill lifting the profit?"),
    ("sbc", "Who pays the staff: the company or you?"),
    ("claims", "Do other owners rank ahead of you?"),
)
RISK_TITLES = dict(RISK_CHECKS)
RISK_STATE_ORDER = ("look", "ok", "na")
RISK_GROUPS = {"look": "Look closer", "ok": "Nothing unusual", "na": "Cannot be checked"}
RISK_KIND = {"look": "mixed", "ok": "strong", "na": "insufficient"}      # the row colours the pillar list already uses
RISK_INTRO = ("Things a balance sheet does not say on its face, worked out from the annual statements Yahoo provides. "
              "Information only: nothing here changes a score, a label, a price or the valuation. Anything under Look "
              "closer is a question to ask, not a finding.")
RISK_STRESS_POINTER = ("Debt that falls due within a year and the interest bill are on the Stress tests tab, so they are "
                       "not repeated here.")


def _pct(v):
    """A fraction as a percentage: one decimal under 10%, none from 10% up, and plain '0%' for what rounds to zero."""
    r = round(v * 100, 1)
    if r == 0:
        return "0%"
    return f"{r:.0f}%" if abs(r) >= 10 else f"{r:.1f}%"


def _bold(text):
    return f"**{text}**"


def _moved(v):
    """'grew 34%', 'fell 5%' or 'was unchanged' for a change given as a fraction."""
    r = round(v * 100, 1)
    return "was unchanged" if r == 0 else f"{'grew' if v > 0 else 'fell'} {_bold(_pct(abs(v)))}"


_BACK = ("", "a year earlier", "two years earlier", "three years earlier")


def _years_text(parts, days):
    """['0.6 times profit', '0.7 times'] over two year-ends -> '0.6 times profit in the year to 2026-03-31 and 0.7 times a year
    earlier'. The first year is named by its date, the others by how far back they are."""
    bits = [f"{parts[0]} in the year to {days[0]}"]
    bits += [f"{p} {_BACK[i] if i < len(_BACK) else f'{i} years earlier'}" for i, p in enumerate(parts[1:], 1)]
    return bits[0] if len(bits) == 1 else ", ".join(bits[:-1]) + " and " + bits[-1]


def _consecutive(days, n=RISK_YEARS):
    """Up to n period ends, newest first, each about a year before the one ahead of it. A missing year ends the run: a gap is
    never bridged, so the years a check compares are always neighbours."""
    pool = sorted(set(days), reverse=True)
    if not pool:
        return []
    run = [pool[0]]
    while len(run) < n:
        earlier = _year_before(pool, run[-1])
        if earlier is None:
            break
        run.append(earlier)
    return run


_NOT_A_NUMBER = re.compile(r"(?i)(?<![a-z])(?:nan|inf|infinity)(?![a-z])")


def risk_row(key, state, reading, figure="n/a", detail=None):
    return {"key": key, "title": RISK_TITLES[key], "state": state, "reading": reading, "figure": figure,
            "detail": detail or {}}


def _risk_na(key, reading, detail=None):
    return risk_row(key, "na", reading, "n/a", detail)


def _risk_cash(inc, cf, fs):
    key = "cash"
    ni = _by_day(inc, "Net Income", "Net Income Common Stockholders")
    ocf = _by_day(cf, "Operating Cash Flow", "Cash Flow From Continuing Operating Activities")
    both = set(ni) & set(ocf)
    if not both:
        return _risk_na(key, "Yahoo has no net income and cash from operations for the same year, so profit cannot be set "
                             "against cash.")
    d0 = max(both)
    if ni[d0] <= 0:
        return _risk_na(key, f"The company reported a loss in the year to {d0} (net income {fmt_big(ni[d0], fs)}), so "
                             f"profit cannot be set against cash. Cash from operations was {fmt_big(ocf[d0], fs)}.",
                        {"latest": d0})
    run = _consecutive({d for d in both if ni[d] > 0})
    ratios = [ocf[d] / ni[d] for d in run]
    cum = sum(ocf[d] for d in run) / sum(ni[d] for d in run)
    look = ratios[0] < RISK_CASH_LATEST or (len(run) >= 2 and cum < RISK_CASH_LOOK)
    parts = [f"{_bold(f'{ratios[0]:.1f} times')} profit"] + [f"{r:.1f} times" for r in ratios[1:]]
    return risk_row(key, "look" if look else "ok", f"Cash from operations was {_years_text(parts, run)}.",
                    f"{ratios[0]:.1f}x", {"days": run, "ratios": ratios, "cumulative": cum})


def _risk_pace(key, stock, flow, subject, flow_name, flow_item, days_line, missing, fs):
    """Receivables against sales, stock against the cost of goods sold, payables against the cost of goods sold: how many days
    of the year's flow the year-end balance holds, and whether the balance has grown faster than the flow."""
    if not stock:
        return _risk_na(key, missing)
    both = {d for d in stock if flow.get(d, 0.0) > 0}
    if not both:
        return _risk_na(key, f"Yahoo has no {flow_item} for the years in which it shows {subject.lower()}, so the two "
                             "cannot be compared.")
    run = _consecutive(both)
    days = [stock[d] / flow[d] * 365 for d in run]
    g_stock, g_flow = _change(stock, run[0]), _change(flow, run[0])
    gap = None if g_stock is None or g_flow is None else g_stock - g_flow
    material = days[0] >= RISK_PACE_MIN_DAYS
    rising = len(run) >= 3 and days[0] > days[1] > days[2] and days[0] - days[2] >= RISK_DAYS_RISE
    look = material and ((gap is not None and gap >= RISK_PACE_GAP) or rising)
    if g_stock is not None and g_flow is not None:
        first = f"{subject} {_moved(g_stock)} in the year to {run[0]} while {flow_name} {_moved(g_flow)}."
    else:
        first = (f"At the end of the year to {run[0]}, {subject.lower()} stood at {fmt_big(stock[run[0]], fs)} against "
                 f"{flow_name} of {fmt_big(flow[run[0]], fs)} for the year.")
    series = _bold(", then ".join(f"{x:.0f}" for x in reversed(days)))
    return risk_row(key, "look" if look else "ok", f"{first} {days_line.format(series)}", f"{days[0]:.0f} d",
                    {"days": days, "run": run, "g_stock": g_stock, "g_flow": g_flow, "gap": gap, "material": material,
                     "rising": rising})


def _risk_intangibles(bal, fs):
    key = "intangibles"
    assets = _by_day(bal, "Total Assets")
    intang = _by_day(bal, "Goodwill And Other Intangible Assets")
    if not intang:                                    # build it from the two parts, whichever of them Yahoo shows
        gw, other = _by_day(bal, "Goodwill"), _by_day(bal, "Other Intangible Assets")
        intang = {d: gw.get(d, 0.0) + other.get(d, 0.0) for d in set(gw) | set(other)}
    if not intang:
        return _risk_na(key, "Yahoo shows no goodwill or intangible-assets line for this company. That usually means it has "
                             "none, but Yahoo does not say so.")
    both = {d for d in intang if assets.get(d, 0.0) > 0}
    if not both:
        return _risk_na(key, "Yahoo has no total assets for the same year, so the share of assets cannot be worked out.")
    d0 = max(both)
    g = max(intang[d0], 0.0)
    share = g / assets[d0]
    before = _year_before(sorted(both), d0)
    share_before = None if before is None else max(intang[before], 0.0) / assets[before]
    equity = _by_day(bal, "Stockholders Equity", "Common Stock Equity").get(d0)
    eq_share = g / equity if equity is not None and equity > 0 else None
    tbv = _by_day(bal, "Tangible Book Value").get(d0)
    if tbv is None and equity is not None:
        tbv = equity - g
    shares = _by_day(bal, "Ordinary Shares Number", "Share Issued").get(d0)
    tbv_ps = tbv / shares if tbv is not None and shares is not None and shares > 0 else None
    look = share >= RISK_INTANG_ASSETS or (eq_share is not None and eq_share >= RISK_INTANG_EQUITY) \
        or (tbv is not None and tbv < 0)
    text = f"Goodwill and other intangibles are {_bold(_pct(share))} of total assets"
    text += f" ({_pct(share_before)} a year earlier)" if share_before is not None else ""
    text += f" and {_bold(_pct(eq_share))} of shareholders' equity." if eq_share is not None else "."
    if equity is not None and equity <= 0:
        text += " Shareholders' equity is zero or negative."
    if tbv_ps is not None:
        text += f" Tangible book value is {_bold(_signed_price(tbv_ps, fs))} a share."
    elif tbv is not None:
        text += f" Tangible book value is {_bold(fmt_big(tbv, fs))}."
    return risk_row(key, "look" if look else "ok", text, _pct(share),
                    {"day": d0, "share": share, "share_before": share_before, "eq_share": eq_share, "tbv": tbv,
                     "tbv_per_share": tbv_ps})


def _risk_oneoffs(inc, fs):
    key = "oneoffs"
    ni = _by_day(inc, "Net Income Common Stockholders", "Net Income")
    norm = _by_day(inc, "Normalized Income")
    unusual = _by_day(inc, "Total Unusual Items")
    if not norm:
        return _risk_na(key, "Yahoo gives no normalised profit for this company, so one-off items cannot be told apart from "
                             "the rest.")
    both = {d for d in norm if ni.get(d, 0.0) != 0}
    if not both:
        return _risk_na(key, "Yahoo has no reported profit, or it is zero, in the years with a normalised profit, so the two "
                             "cannot be compared.")
    run = _consecutive(both)
    gaps = [(ni[d] - norm[d]) / abs(ni[d]) for d in run]
    big = [abs(x) >= RISK_ONEOFF for x in gaps]
    look = big[0] or sum(big) >= 2
    g0 = gaps[0]
    if round(g0 * 100, 1) == 0:
        text = f"Reported profit and Yahoo's normalised profit were the same in the year to {run[0]}."
    else:
        text = (f"Reported profit was {_bold(_pct(abs(g0)))} {'above' if g0 > 0 else 'below'} Yahoo's normalised profit in the "
                f"year to {run[0]}.")
        if big[0]:
            text += " One-off gains lifted it." if g0 > 0 else " One-off charges held it down."
    if look and len(run) >= 2:
        text += f" The gap was {RISK_ONEOFF * 100:.0f}% or more in {sum(big)} of the last {len(run)} years."
    u = unusual.get(run[0])
    if u:
        text += f" Unusual items before tax: {fmt_big(abs(u), fs)} ({'a gain' if u > 0 else 'a charge'})."
    return risk_row(key, "look" if look else "ok", text, _pct(abs(g0)),
                    {"days": run, "gaps": gaps, "unusual": u})


def _risk_tax(inc):
    key = "tax"
    pretax, tax = _by_day(inc, "Pretax Income"), _by_day(inc, "Tax Provision")
    both = set(pretax) & set(tax)
    if not both:
        return _risk_na(key, "Yahoo has no tax figure next to profit before tax, so the tax rate cannot be worked out.")
    d0 = max(both)
    if pretax[d0] <= 0:
        return _risk_na(key, f"Profit before tax was zero or negative in the year to {d0}, so a tax rate means little.",
                        {"latest": d0})
    run = _consecutive({d for d in both if pretax[d] > 0})
    rates = [tax[d] / pretax[d] for d in run]

    def shown(r):
        return f"a credit of {_pct(abs(r))}" if r < 0 else _pct(r)

    parts = [f"{_bold(shown(rates[0]))} of profit before tax"] + [shown(r) for r in rates[1:]]
    return risk_row(key, "look" if rates[0] < RISK_TAX_LOW else "ok", f"Tax was {_years_text(parts, run)}.",
                    _pct(rates[0]), {"days": run, "rates": rates})


def _risk_sbc(cf, fs):
    key = "sbc"
    sbc = _by_day(cf, "Stock Based Compensation")
    ocf = _by_day(cf, "Operating Cash Flow", "Cash Flow From Continuing Operating Activities")
    if not sbc:
        return _risk_na(key, "Yahoo has no share-based pay line for this company. For Indian companies it is often missing.")
    both = set(sbc) & set(ocf)
    if not both:
        return _risk_na(key, "Yahoo has no cash from operations for the years with a share-based pay figure.")
    d0 = max(both)
    if ocf[d0] <= 0:
        return _risk_na(key, f"Cash from operations was zero or negative in the year to {d0}, so share-based pay "
                             f"({fmt_big(sbc[d0], fs)}) cannot be set against it.", {"latest": d0})
    run = _consecutive({d for d in both if ocf[d] > 0})
    shares = [max(sbc[d], 0.0) / ocf[d] for d in run]
    parts = [f"{_bold(_pct(shares[0]))} of cash from operations"] + [_pct(s) for s in shares[1:]]
    return risk_row(key, "look" if shares[0] >= RISK_SBC_OCF else "ok",
                    f"Share-based pay was {_years_text(parts, run)}.", _pct(shares[0]), {"days": run, "shares": shares})


def _risk_claims(bal, fs):
    key = "claims"
    minority = _by_day(bal, "Minority Interest")
    pref = _by_day(bal, "Preferred Stock", "Preferred Securities Outside Stock Equity")
    if not minority and not pref:
        return _risk_na(key, "Yahoo shows neither a minority-interest nor a preferred-share line for this company. That "
                             "usually means there are none, but Yahoo does not say so.")
    d0 = max(set(minority) | set(pref))
    mi, pf = max(minority.get(d0, 0.0), 0.0), max(pref.get(d0, 0.0), 0.0)
    total = mi + pf
    if total == 0:
        return risk_row(key, "ok", f"The balance sheet shows no minority interest or preferred shares in the year to {d0}.",
                        "0%", {"day": d0, "total": 0.0, "share": 0.0})
    gross = _by_day(bal, "Total Equity Gross Minority Interest").get(d0)
    if gross is None:
        own = _by_day(bal, "Stockholders Equity", "Common Stock Equity").get(d0)
        gross = None if own is None else own + mi
    share = total / gross if gross is not None and gross > 0 else None
    items = []
    if d0 in minority:
        items.append(f"minority interest of {_bold(fmt_big(mi, fs))}")
    if d0 in pref:
        items.append(f"preferred shares of {_bold(fmt_big(pf, fs))}")
    text = f"In the year to {d0} the balance sheet shows {' and '.join(items)}"
    if share is not None:
        text += f", together {_bold(_pct(share))} of total equity."
    else:
        text += ". Total equity is not available, so their share of it cannot be worked out."
    state = "na" if share is None else "look" if share >= RISK_CLAIMS else "ok"
    return risk_row(key, state, text, "n/a" if share is None else _pct(share), {"day": d0, "total": total, "share": share})


RISK_TEXT = {                      # key -> (why it matters, where to look, when the row says "look closer")
    "cash": (
        "Profit is an accounting figure; cash is what actually arrives. When profit keeps running ahead of cash, the "
        "difference is usually money still owed by customers or tied up in stock, and it can reverse.",
        "The cash flow statement: the lines for change in receivables and change in inventory.",
        f"Cash from operations was under {RISK_CASH_LATEST:.1f} times profit in the latest year, or under "
        f"{RISK_CASH_LOOK:.1f} times over the years shown (when there are two or more)."),
    "receivables": (
        "Sales are counted when the goods are delivered, not when the money arrives. If receivables grow much faster than "
        "sales, customers may be paying later, or sales may have been brought forward or booked on easy terms. Money that "
        "is never collected is written off later.",
        "The balance sheet line for receivables and, in the notes, how old they are and how much is set aside for bad debts.",
        f"Receivables grew {RISK_PACE_GAP * 100:.0f} points or more faster than sales in the latest year, or the days to "
        f"collect rose in each of the last two years and by {RISK_DAYS_RISE} days or more in all. Not used when it takes "
        f"under {RISK_PACE_MIN_DAYS} days to collect."),
    "inventory": (
        "Stock that grows faster than the cost of what is being sold may not sell at full price. Unsold goods are written "
        "down later, and the write-down comes out of profit.",
        "The balance sheet line for inventory and the inventory note: raw materials, work in progress, finished goods and "
        "any write-downs.",
        f"Inventory grew {RISK_PACE_GAP * 100:.0f} points or more faster than the cost of goods sold in the latest year, or "
        f"the days of stock rose in each of the last two years and by {RISK_DAYS_RISE} days or more in all. Not used when "
        f"stock is under {RISK_PACE_MIN_DAYS} days."),
    "payables": (
        "Paying suppliers later keeps cash in the company, so cash from operations looks better for a while. The effect "
        "reverses if suppliers ask for faster payment, and it can also mean the company is short of cash.",
        "The balance sheet line for accounts payable and the cash flow line for change in payables.",
        f"Payables grew {RISK_PACE_GAP * 100:.0f} points or more faster than the cost of goods sold in the latest year, or "
        f"the days to pay rose in each of the last two years and by {RISK_DAYS_RISE} days or more in all. Not used when it "
        f"takes under {RISK_PACE_MIN_DAYS} days to pay."),
    "intangibles": (
        "Goodwill is what a company paid for other businesses above the value of their assets, and intangibles are things "
        "such as brands and licences. They can be written down if a deal or a brand disappoints, and a write-down cuts "
        "equity and profit without any cash leaving.",
        "The balance sheet lines for goodwill and intangible assets, and the notes on impairment testing.",
        f"Goodwill and other intangibles are {RISK_INTANG_ASSETS * 100:.0f}% or more of total assets, or "
        f"{RISK_INTANG_EQUITY * 100:.0f}% or more of shareholders' equity, or tangible book value is below zero."),
    "oneoffs": (
        "A gain from selling an asset or a tax credit can lift one year's profit without being repeatable, and a large "
        "write-off can hide what the business really earns. Yahoo works out a normalised profit that leaves such items out.",
        "The income statement lines for gains and losses on sales, impairments and other items, and the company's own note "
        "on exceptional items.",
        f"Reported profit was {RISK_ONEOFF * 100:.0f}% or more away from Yahoo's normalised profit in the latest year, or "
        "in two of the years shown."),
    "tax": (
        "A tax holiday, past losses being used up or a one-off credit can make the tax bill small for a few years. When "
        "it returns to the normal rate, profit falls even if the business does not change.",
        "The income tax note: it reconciles the statutory rate to the rate the company actually paid.",
        f"Tax was under {RISK_TAX_LOW * 100:.0f}% of profit before tax in the latest year (or a credit)."),
    "sbc": (
        "Pay in shares does not use cash, so it is added back in cash from operations and free cash flow looks bigger. "
        "The cost is carried by shareholders, whose slice of the company shrinks when new shares are issued.",
        "The cash flow line for stock-based compensation, and the share count over the years.",
        f"Share-based pay was {RISK_SBC_OCF * 100:.0f}% or more of cash from operations in the latest year."),
    "claims": (
        "Minority shareholders in a subsidiary own part of its profit and assets, and preferred shareholders are paid before "
        "ordinary shareholders. Consolidated revenue and cash flow include all of it, but only part belongs to you.",
        "The balance sheet lines for minority (non-controlling) interest and preferred stock, and the note on subsidiaries.",
        f"Minority interest and preferred shares together were {RISK_CLAIMS * 100:.0f}% or more of total equity."),
}
RISK_BLIND = {                     # market -> (intro, [(what, where)]): the risks that never appear in a statement
    "IN": ("These can hurt a company and never appear in the figures above. For an Indian stock, read them yourself:",
           (("Promoter shares pledged for loans", "NSE or BSE company page, shareholding pattern."),
            ("Court cases and guarantees", "Annual report, note on contingent liabilities."),
            ("Deals with related companies", "Annual report, note on related-party transactions."),
            ("The auditor's remarks", "First pages of the annual report: the independent auditor's report."),
            ("Loans to group companies", "Annual report, notes on loans and investments."))),
    "US": ("These can hurt a company and never appear in the figures above. For a US stock, read them in the annual report "
           "(Form 10-K), and see the filings listed under Context:",
           (("What management says could go wrong", "Item 1A, Risk Factors."),
            ("Lawsuits, guarantees and purchase commitments", "The note on commitments and contingencies."),
            ("Dependence on a few customers or suppliers", "The notes on concentrations and on segments."),
            ("The auditor's remarks", "The report of the independent auditor, including any critical audit matters."),
            ("Loan conditions", "The note on debt: covenants, and what happens if one is broken."))),
    None: ("These can hurt a company and never appear in the figures above. Read them in the company's own annual report:",
           (("Court cases and guarantees", "The note on contingent liabilities."),
            ("Deals with related companies", "The note on related-party transactions."),
            ("The auditor's remarks", "The independent auditor's report at the front of the accounts."),
            ("Loans to group companies", "The notes on loans and investments."),
            ("Shares pledged by the owners", "The stock exchange's shareholding disclosure, where there is one."))),
}
RISK_HELP = (
    "**Cash against profit:** cash from operations divided by net income, for up to three years in a row.",
    "**Receivables, stock, payables:** the year-end balance divided by the year's sales (receivables) or cost of goods "
    "sold (stock and payables), times 365, which gives days. The row also sets the balance's growth beside the growth of "
    "sales or of the cost of goods sold. A row is looked at only when it holds at least "
    f"{RISK_PACE_MIN_DAYS} days.",
    "**Goodwill and other intangibles:** Yahoo's own line, or goodwill plus other intangible assets when it has no combined "
    "line, against total assets and shareholders' equity. Tangible book value is Yahoo's figure, or equity less "
    "intangibles, divided by the share count.",
    "**One-offs:** reported net income against Yahoo's normalised income, which removes the unusual items Yahoo can see.",
    "**Tax:** the tax charge divided by profit before tax, for years with a profit before tax.",
    "**Share-based pay:** the cash flow statement's stock-based compensation divided by cash from operations.",
    "**Other owners:** minority (non-controlling) interest plus preferred shares, divided by total equity including the "
    "minority.",
    "**Cannot be checked:** Yahoo has no figure for it (a missing line is not read as zero), or the year it needs is not "
    "one of the neighbouring annual statements. A year that is missing is never bridged.",
    "Every cut-off is a rule of thumb, not a calibrated test. A company can pass all nine and still have a problem, and "
    "can be flagged on several and be fine.",
)
RISK_RESEARCH = (
    "Why these figures are shown and not scored: studies of US companies found that, on average, firms whose profits ran "
    "well ahead of their cash flow went on to earn weaker returns (Sloan, 1996), and a model for spotting companies that "
    "had manipulated their reported earnings uses, among other things, receivables growing faster than sales (Beneish, "
    "1999). Goodwill write-downs have been found to come late (Li and Sloan, 2017). Those are averages from older samples, "
    "published patterns have tended to weaken once they became known (McLean and Pontiff, 2016), and none of it says "
    "anything about this particular company."
)


def hidden_risks(snap, m):
    """The nine checks for one company, from the annual statements in its snapshot. Information only. -> {rows, counts,
    notes, latest, market}; every row has a state of look, ok or na, and a check that fails for any reason becomes na."""
    snap = snap if isinstance(snap, dict) else {}
    m = m if isinstance(m, dict) else {}
    inc, bal, cf = snap.get("income"), snap.get("balance"), snap.get("cashflow")
    fs = m.get("fin_sym") or "$"
    revenue = _by_day(inc, "Total Revenue", "Operating Revenue")
    cogs = _by_day(inc, "Cost Of Revenue", "Reconciled Cost Of Revenue")
    work = {
        "cash": lambda: _risk_cash(inc, cf, fs),
        "receivables": lambda: _risk_pace(
            "receivables", _by_day(bal, "Accounts Receivable", "Receivables", "Gross Accounts Receivable"), revenue,
            "Receivables", "sales", "sales figure", "It took {} days to collect.",
            "Yahoo shows no receivables line for this company. A business that is paid at the till has none.", fs),
        "inventory": lambda: _risk_pace(
            "inventory", _by_day(bal, "Inventory"), cogs, "Inventory", "the cost of goods sold", "cost-of-goods-sold figure",
            "Days of stock held: {}.",
            "Yahoo shows no inventory line for this company, which is normal for a business that holds no stock.", fs),
        "payables": lambda: _risk_pace(
            "payables", _by_day(bal, "Accounts Payable", "Payables"), cogs, "Payables", "the cost of goods sold",
            "cost-of-goods-sold figure", "It took {} days to pay its suppliers.",
            "Yahoo shows no accounts payable line for this company.", fs),
        "intangibles": lambda: _risk_intangibles(bal, fs),
        "oneoffs": lambda: _risk_oneoffs(inc, fs),
        "tax": lambda: _risk_tax(inc),
        "sbc": lambda: _risk_sbc(cf, fs),
        "claims": lambda: _risk_claims(bal, fs),
    }
    rows = []
    for key, _ in RISK_CHECKS:
        try:
            row = work[key]()
            if _NOT_A_NUMBER.search(f"{row['reading']} {row['figure']}"):
                raise ValueError("a figure was not a finite number")        # figures too large or odd to use: say so, not 'nan'
            rows.append(row)
        except Exception as exc:  # noqa: BLE001 - one check that cannot be worked out must never take the others with it
            rows.append(_risk_na(key, "This check could not be worked out from the data Yahoo returned.",
                                 {"error": type(exc).__name__}))
    anchors = (set(revenue) | set(_by_day(bal, "Total Assets"))
               | set(_by_day(cf, "Operating Cash Flow", "Cash Flow From Continuing Operating Activities")))
    notes = []
    if not anchors:
        notes.append("Yahoo returned no annual statements for this company, so none of these checks can be worked out.")
    if m.get("currency_mismatch"):
        notes.append(f"Yahoo reports this company's statements in {m.get('fin_currency')} and its price in "
                     f"{m.get('currency')}. Amounts here are in {m.get('fin_currency')}.")
    return {"rows": rows, "counts": {s: sum(1 for r in rows if r["state"] == s) for s in RISK_STATE_ORDER},
            "notes": notes, "latest": max(anchors) if anchors else None, "market": market_for(m)}


# ══════════════════════════════════════════════════════════════════════════════
# 4. SCORING MODEL (shared by both lenses)
# ══════════════════════════════════════════════════════════════════════════════
@dataclass
class Pillar:
    ref: str
    group: str
    name: str
    weight: float             # percent; only relative weights matter
    value: Optional[float]    # raw metric, None = unavailable
    display: str              # formatted metric, "n/a" when unavailable
    score: Optional[int]      # 1 (poor) .. 5 (excellent); None = left out of the score
    note: str = ""


def tier(value, cuts, higher=True):
    """Map a metric to 5..1 using four cut-offs ordered from best to worst. None stays None."""
    if value is None:
        return None
    for score, cut in zip((5, 4, 3, 2), cuts):
        if (value >= cut) if higher else (value <= cut):
            return score
    return 1


def summarize(pillars):
    """Weighted composite over pillars that have data -> (score, coverage, group_scores)."""
    total_w = sum(p.weight for p in pillars)
    have = [p for p in pillars if p.score is not None]
    w_have = sum(p.weight for p in have)
    coverage = w_have / total_w if total_w else 0.0
    score = sum(p.weight * p.score for p in have) / w_have if w_have else None
    groups = {}
    for g in dict.fromkeys(p.group for p in pillars):
        gp = [p for p in have if p.group == g]
        gw = sum(p.weight for p in gp)
        groups[g] = sum(p.weight * p.score for p in gp) / gw if gw else None
    return score, coverage, groups


def decide(score, coverage, min_cov, hard, soft):
    """Composite + coverage + safety gates -> (kind, label, reason)."""
    if score is None or coverage < min_cov:
        return (
            "insufficient",
            LABELS["insufficient"],
            f"Only {coverage:.0%} of the pillar weight has data (minimum {min_cov:.0%}), so no result is issued. "
            "Try another ticker or fill in the missing inputs.",
        )
    kind = "strong" if score >= STRONG_MIN else "mixed" if score >= MIXED_MIN else "weak"
    reason = f"Composite score {score:.2f} out of 5."
    if hard:
        reason += " Capped at Weak by a hard safety gate." if kind != "weak" else " A hard safety gate also triggered."
        kind = "weak"
    elif soft and kind == "strong":
        reason += " Capped at Mixed by a safety gate."
        kind = "mixed"
    return kind, LABELS[kind], reason


# ══════════════════════════════════════════════════════════════════════════════
# 5. PUBLIC EQUITY SCREEN
# ══════════════════════════════════════════════════════════════════════════════
def build_public_pillars(m):
    """15 pillars, each measuring a different thing. Weights add to 100."""
    out = []

    def add(ref, group, name, weight, value, fmt, cuts, higher, note):
        out.append(Pillar(ref, group, name, weight, value, fmt(value) if value is not None else "n/a",
                          tier(value, cuts, higher), note))

    g1, g2, g3, g4 = "Moat & growth", "Returns & balance sheet", "Valuation", "Governance & capital allocation"
    pct = lambda v: f"{v * 100:.1f}%"

    add("1.1", g1, "Gross margin level", 7, m["gross_margin"], pct, (0.50, 0.35, 0.20, 0.10), True,
        "Pricing power. Absolute thresholds, not sector-adjusted.")
    add("1.2", g1, "Gross margin trend", 5, m["gm_trend_pp"], lambda v: f"{v:+.1f} pp", (2, -1, -4, -8), True,
        "Change across the available annual filings. Erosion is an early moat warning.")
    add("1.3", g1, "Operating margin", 6, m["op_margin"], pct, (0.25, 0.15, 0.08, 0.03), True,
        "Cost discipline after overheads. Not sector-adjusted.")
    add("1.4", g1, "Revenue CAGR", 7, m["rev_cagr"], lambda v: f"{v * 100:.1f}% ({m['rev_years']}y)",
        (0.15, 0.08, 0.03, 0.0), True, "Compound growth from annual filings (needs 3+ years).")
    add("1.5", g1, "Net income CAGR", 6, m["ni_cagr"], lambda v: f"{v * 100:.1f}% ({m['ni_years']}y)",
        (0.15, 0.08, 0.03, 0.0), True, "Needs positive net income at both ends of the period.")

    add("2.1", g2, "Return on capital", 10, m["roc"], lambda v: f"{m['roc_label']}: {v * 100:.1f}%",
        (0.20, 0.15, 0.10, 0.05), True, "ROIC preferred. Falls back to average ROE, which leverage can inflate.")
    add("2.2", g2, "Debt / equity", 7, m["de"], lambda v: f"{v:.0f}%", (30, 75, 150, 250), False,
        "Yahoo reports a percentage and includes leases. n/a when book equity is negative.")
    add("2.3", g2, "Interest coverage", 8, m["int_cov"],
        lambda v: "No debt" if m["no_debt"] else (">50x" if v > 50 else f"{v:.1f}x"),
        (10, 6, 3, 1.5), True, "EBIT divided by interest expense (latest annual filing).")
    add("2.4", g2, "FCF conversion", 7, m["fcf_conv"], lambda v: f"{v * 100:.0f}% of net income",
        (1.0, 0.8, 0.6, 0.3), True, "Free cash flow / net income: are the earnings backed by cash?")
    yrs, neg = m["fcf_years"], m["fcf_neg_years"]
    add("2.5", g2, "FCF consistency", 7, (yrs - neg) / yrs if yrs >= 3 else None,
        lambda v: f"{yrs - neg} of {yrs} years positive", (1.0, 0.75, 0.5, 0.25), True,
        "Share of recent annual filings with positive free cash flow (needs 3+ years).")

    add("3.1", g3, "FCF yield", 8, m["fcf_yield"], pct, (0.06, 0.04, 0.025, 0.01), True,
        "Trailing FCF / market cap. Skipped if reporting and trading currencies differ.")
    add("3.2", g3, "PEG", 7, m["peg"], lambda v: f"{v:.2f}x ({m['peg_source']})", (1.0, 1.5, 2.0, 3.0), False,
        "P/E relative to growth. n/a when growth or P/E is not meaningful.")

    add("4.1", g4, "Insider ownership", 5, m["insider_pct"], lambda v: f"{v:.1f}%", (10, 3, 1, 0.25), True,
        "Skin in the game. Low is normal for professionally managed large caps; promoter pledging is not captured.")
    add("4.2", g4, "Share count trend", 7, m["share_cagr"], lambda v: f"{v * 100:+.1f}% a year",
        (-0.015, 0.005, 0.02, 0.04), False, m["share_note"] or "Negative = net buybacks, positive = dilution.")
    add("4.3", g4, "Analyst consensus", 3, m["analyst_mean"], lambda v: f"{v:.1f} (1 = strong buy, 5 = sell)",
        (1.8, 2.4, 3.0, 3.5), False, "Sentiment only, so low weight. Needs 3+ analysts.")
    return out


def public_gates(m):
    """Returns (hard_gates, soft_gates, red_flags), each a list of (title, detail)."""
    hard, soft, flags = [], [], []

    if m["ni_ttm"] is not None and m["ni_ttm"] <= 0:
        hard.append(("Loss-making", "Trailing net income is zero or negative, so this is not a profitable compounder."))
    ic = m["int_cov"]
    if ic is not None and ic < 1.5:
        hard.append(("Interest coverage below 1.5x", f"EBIT covers interest only {ic:.1f}x."))
    elif ic is not None and ic < 3:
        soft.append(("Interest coverage below 3x", f"EBIT covers interest only {ic:.1f}x."))
    if m["fcf_years"] >= 3 and m["fcf_neg_years"] >= 3:
        hard.append(("Persistent negative free cash flow",
                     f"FCF was negative in {m['fcf_neg_years']} of the last {m['fcf_years']} annual filings."))
    if m["de"] is not None and m["de"] > 150:
        soft.append(("Debt / equity above 150%", f"Debt is {m['de']:.0f}% of book equity."))
    if m["nd_ebitda"] is not None and m["nd_ebitda"] > 4:
        soft.append(("Net debt above 4x EBITDA", f"Net debt is {m['nd_ebitda']:.1f}x EBITDA."))
    if m["fcf_ttm"] is not None and m["fcf_ttm"] < 0:
        soft.append(("Negative trailing free cash flow", "The business is not currently self-funding."))
    if m["share_cagr"] is not None and m["share_cagr"] > 0.03:
        soft.append(("Heavy share dilution", f"Share count is growing {m['share_cagr'] * 100:.1f}% a year."))
    if m["rev_cagr"] is not None and m["rev_cagr"] < 0:
        soft.append(("Shrinking revenue", f"Revenue CAGR is {m['rev_cagr'] * 100:.1f}%."))

    if m["peg"] is not None and m["peg"] > 2.5:
        flags.append(("PEG above 2.5x", f"PEG is {m['peg']:.2f}x: the price already assumes strong growth."))
    if m["roc"] is not None and m["roc"] < 0.08:
        flags.append(("Low capital efficiency",
                      f"{m['roc_label']} is {m['roc'] * 100:.1f}%, below a typical 8-10% cost of capital."))
    if m["fcf_conv"] is not None and m["fcf_conv"] < 0.5:
        flags.append(("Weak cash conversion", f"FCF is only {m['fcf_conv'] * 100:.0f}% of net income."))
    if m["sbc_pct"] is not None and m["sbc_pct"] > 0.10:
        flags.append(("Heavy stock-based compensation",
                      f"SBC is {m['sbc_pct'] * 100:.0f}% of revenue, a real cost that FCF hides."))
    if m["op_margin"] is not None and m["op_margin"] < 0.05:
        flags.append(("Thin operating margin", f"Operating margin is {m['op_margin'] * 100:.1f}%."))
    if m["neg_equity"]:
        flags.append(("Negative book equity", "D/E and ROE are not meaningful. Check net debt / EBITDA instead."))
    return hard, soft, flags


def forward_model(m, cfg):
    """Illustrative 2-year EPS / price path -> (result dict or None, reason if None).

    Growth = conservative multi-year growth, capped. Exit P/E = lower of today's P/E and the
    PEG-implied P/E, so the multiple can stay flat or shrink but never expands. Fair value = year-2
    price discounted at the required return. The entry price adds a margin of safety. Analyst targets
    are never used. The required return is cfg["req_return"] and the exit-multiple floor is cfg["min_pe"]
    when present (else MIN_PE): that is how the optional rate links reach the model.
    """
    if m["currency_mismatch"]:
        return None, ("Prices are quoted in one currency and financials reported in another (typical for ADRs), "
                      "so per-share forecasts are skipped to avoid mixing currencies.")
    eps0, price = m["eps_ttm"], m["price"]
    if eps0 is None or eps0 <= 0 or price is None or price <= 0:
        return None, "Trailing EPS or price is unavailable (or EPS is not positive), so no forward valuation is produced."
    hist = [x for x in (m["ni_cagr"], m["rev_cagr"]) if x is not None]
    if hist:
        g_raw = GROWTH_BASES[cfg["growth_basis"]](hist)
    elif m["earn_growth"] is not None:
        g_raw = m["earn_growth"]
    else:
        return None, "No growth history is available, so no forward valuation is produced."
    g = min(max(g_raw, 0.0), cfg["max_growth"])
    floor = cfg.get("min_pe", MIN_PE)  # the fixed 15x unless the optional rate link has replaced it
    pe_peg = min(cfg["max_pe"], max(floor, cfg["target_peg"] * g * 100))
    mult = min(m["pe_ttm"], pe_peg) if m["pe_ttm"] else pe_peg
    eps1 = eps0 * (1 + g)
    eps2 = eps1 * (1 + g * EPS_GROWTH_FADE)
    p1, p2 = eps1 * mult, eps2 * mult
    fair = p2 / (1 + cfg["req_return"]) ** 2
    entry = fair * (1 - cfg["mos"])
    ni0 = m["ni_ttm"]
    return {
        "g_raw": g_raw, "g": g, "pe_peg": pe_peg, "mult": mult, "min_pe": floor, "req_return": cfg["req_return"],
        "eps": [eps0, eps1, eps2],
        "ni": [ni0, ni0 * eps1 / eps0 if ni0 is not None else None, ni0 * eps2 / eps0 if ni0 is not None else None],
        "prices": [price, p1, p2],
        "fair": fair, "entry": entry,
        "implied": (p2 / price) ** 0.5 - 1,
    }, ""


# ══════════════════════════════════════════════════════════════════════════════
# 5b. RATE LINKS AND STRESS TESTS  (version 2, optional; none of this touches a pillar score)
# ══════════════════════════════════════════════════════════════════════════════
def fmt_rate(v):
    """0.0985 -> '9.85%'. A whole rate such as 0.10 prints as '10%'."""
    text = f"{v * 100:.2f}".rstrip("0").rstrip(".")
    return text + "%"


def default_rates(cfg):
    """The fixed assumptions, untouched. Every stock gets exactly this unless a rate link is switched on."""
    return {"req_return": cfg["req_return"], "min_pe": MIN_PE, "r_linked": False, "floor_linked": False,
            "market": None, "y10": None, "r_implied": None, "g_lt": None, "lines": [], "notes": []}


def market_for(m):
    """Which rate curve applies to a stock, judged from its trading currency: 'US', 'IN' or None."""
    cur = (m.get("currency") or "").upper()
    if cur == "USD":
        return "US"
    if cur == "INR" or (not cur and str(m.get("ticker") or "").upper().endswith((".NS", ".BO"))):
        return "IN"
    return None


def filings_market(m):
    """'US' when the SEC lookup applies: a listing that trades in US dollars or, in the reduced-data mode, where Yahoo gave
    no currency at all, a plain ticker (Yahoo ends every non-US listing with a dot and a code). Otherwise None."""
    if market_for(m) == "US":
        return "US"
    ticker = str(m.get("ticker") or "").strip().upper()
    if m.get("reduced") and not str(m.get("currency") or "").strip() and ticker and listing_scope(ticker) == "US":
        return "US"
    return None


def linked_required_return(y10, erp):
    """10-year government yield plus the equity risk premium, held between REQ_RETURN_MIN and REQ_RETURN_MAX."""
    return min(max(y10 + erp, REQ_RETURN_MIN), REQ_RETURN_MAX)


def linked_floor(r, g_lt):
    """P/E that a business with no growth premium would justify: 1 / (required return - long-run growth),
    held between FLOOR_PE_MIN and FLOOR_PE_MAX."""
    spread = r - g_lt
    if spread <= 0:
        return FLOOR_PE_MAX
    return min(max(1.0 / spread, FLOOR_PE_MIN), FLOOR_PE_MAX)


def us_10y(mc, get_mkt=None, get_fred=None):
    """US 10-year yield as a fraction -> (value or None, source text). A typed override wins over live data."""
    if mc.get("us_y10"):
        return mc["us_y10"], "entered by you"
    errors = []
    found = yield_reading("^TNX", "DGS10", get_mkt or fetch_market_close, get_fred or fetch_fred, errors)
    if found is None:
        return None, "; ".join(errors) or "no data"
    v, as_of, source = found
    return v / 100, f"{source}, {as_of}"


def resolve_rates(m, cfg, get_mkt=None, get_fred=None):
    """Which required return and exit-multiple floor the forward model should use for this stock.

    With both links off (the default) this returns the fixed values from Settings and fetches nothing. A link that
    cannot be applied (unsupported currency, no yield available) falls back to the fixed values and says why.
    """
    out = default_rates(cfg)
    want_r, want_f = bool(cfg.get("link_r")), bool(cfg.get("link_floor"))
    if not (want_r or want_f):
        return out
    mc = cfg.get("macro") or {}
    market = market_for(m)
    if market is None:
        out["notes"].append(
            f"The rate links cover US-dollar and Indian-rupee stocks. This one trades in {m.get('currency') or 'an unknown currency'}, "
            "so the fixed assumptions are used.")
        return out
    if market == "US":
        y10, source = us_10y(mc, get_mkt, get_fred)
    else:
        y10, source = mc.get("in_y10"), "entered by you"
    if y10 is None:
        if market == "US":
            out["notes"].append(f"No US 10-year yield could be loaded ({source}). Type one in under Settings (Macro tab); "
                                "until then the fixed assumptions are used.")
        else:
            out["notes"].append("No India 10-year yield has been entered under Settings (Macro tab), so the "
                                "fixed assumptions are used.")
        return out
    erp = mc.get("erp", DEFAULT_ERP)
    raw_r = y10 + erp
    r_imp = linked_required_return(y10, erp)
    name = "US" if market == "US" else "India"
    out.update(market=market, y10=y10, r_implied=r_imp)
    if want_r:
        out.update(req_return=r_imp, r_linked=True)
        line = f"Required return: {name} 10-year yield {y10 * 100:.2f}% ({source}) + {erp * 100:.1f}% equity risk premium = {fmt_rate(raw_r)}"
        if abs(raw_r - r_imp) > 1e-12:
            line += f", outside the {fmt_rate(REQ_RETURN_MIN)} to {fmt_rate(REQ_RETURN_MAX)} band, so {fmt_rate(r_imp)} is used"
        out["lines"].append(line + ".")
    if want_f:
        g_lt = mc.get("g_us" if market == "US" else "g_in", DEFAULT_G_US if market == "US" else DEFAULT_G_IN)
        floor = linked_floor(r_imp, g_lt)
        raw_f = 1.0 / (r_imp - g_lt) if r_imp > g_lt else None
        out.update(min_pe=floor, floor_linked=True, g_lt=g_lt)
        shown = "no positive spread" if raw_f is None else f"{raw_f:.1f}x"
        line = f"Exit-multiple floor: 1 / ({fmt_rate(r_imp)} - {g_lt * 100:.1f}% long-run growth) = {shown}"
        if raw_f is None or abs(raw_f - floor) > 1e-9:
            line += f", outside the {FLOOR_PE_MIN:.0f}x to {FLOOR_PE_MAX:.0f}x band, so {floor:.1f}x is used"
        out["lines"].append(line + f", replacing the fixed {MIN_PE:.0f}x.")
    return out


def rate_sensitivity(m, fcfg, rates, steps=(-0.02, -0.01, 0.0, 0.01, 0.02)):
    """Fair value and entry price if rates were `step` higher or lower. The step moves the required return one for
    one, and the exit-multiple floor too when that floor is rate-linked."""
    out = []
    for d in steps:
        r = fcfg["req_return"] + d
        if r < 0.02:
            continue
        floor = fcfg.get("min_pe", MIN_PE)
        if rates.get("floor_linked"):
            floor = linked_floor(rates["r_implied"] + d, rates["g_lt"])
        fwd, _ = forward_model(m, {**fcfg, "req_return": r, "min_pe": floor})
        if fwd:
            out.append({"d": d, "r": r, "floor": floor, "fair": fwd["fair"], "entry": fwd["entry"]})
    return out


# ══════════════════════════════════════════════════════════════════════════════
# 5c. LIVE SCENARIO PANEL  (version 2.5: the same model, with its six sliders next to the numbers they move)
# ══════════════════════════════════════════════════════════════════════════════
# The sliders keep their values in st.session_state under the keys below, in the units the slider shows (whole percents
# for the three rates, plain numbers for the other two). valuation_values() turns them into what forward_model reads,
# so the numbers can be worked out before the sliders are drawn and are right in the same run that a slider was moved.
VAL_UI_DEFAULTS = {"val_mos": 20, "val_req": 10, "val_basis": next(iter(GROWTH_BASES)), "val_gmax": 20, "val_peg": 1.5,
                   "val_pe": 30}
VAL_RANGES = {"val_mos": (5, 50), "val_req": (8, 20), "val_gmax": (5, 40), "val_peg": (0.8, 2.5), "val_pe": (12, 45)}
VAL_BASIS_LAST = "val_basis_last"      # the last growth basis chosen: a segmented control can be tapped off
NOTCH = {"max_growth": 0.01, "target_peg": 0.1, "max_pe": 1.0}     # one step of each growth-story slider
BASIS_HINTS = {
    "Conservative": "the lower of profit growth and sales growth",
    "Balanced": "the average of profit growth and sales growth",
    "Optimistic": "the higher of profit growth and sales growth",
}


def ui_to_model(ui):
    """Slider readings -> the settings forward_model reads. Whole percents become fractions. Anything missing,
    non-numeric or outside its slider's range falls back to the default or to the nearest end of the range."""
    def num(key):
        lo, hi = VAL_RANGES[key]
        try:
            v = float(ui.get(key, VAL_UI_DEFAULTS[key]))
        except (TypeError, ValueError):
            v = float(VAL_UI_DEFAULTS[key])
        if not math.isfinite(v):
            v = float(VAL_UI_DEFAULTS[key])
        return min(max(v, lo), hi)

    def known(name):
        return isinstance(name, str) and name in GROWTH_BASES

    basis = ui.get("val_basis")
    if not known(basis):
        basis = ui.get(VAL_BASIS_LAST)
    if not known(basis):
        basis = VAL_UI_DEFAULTS["val_basis"]
    return {"mos": num("val_mos") / 100, "req_return": num("val_req") / 100, "growth_basis": basis,
            "max_growth": num("val_gmax") / 100, "target_peg": round(num("val_peg"), 1),
            "max_pe": float(round(num("val_pe")))}


VAL_DEFAULTS = ui_to_model({})          # 0.20, 0.10, Conservative, 0.20, 1.5, 30.0: what the app has always started with


def seed_valuation():
    """Give every valuation slider its default before it is first drawn."""
    for key, default in VAL_UI_DEFAULTS.items():
        st.session_state.setdefault(key, default)


def valuation_values():
    """The six valuation settings the sliders hold right now, as the model reads them."""
    ss = st.session_state
    return ui_to_model({k: ss.get(k) for k in (*VAL_UI_DEFAULTS, VAL_BASIS_LAST)})


def reset_valuation():
    """Callback for the Reset button: every valuation slider back to its default."""
    for key, default in VAL_UI_DEFAULTS.items():
        st.session_state[key] = default


def restore_basis():
    """Callback for the growth-basis switch. Tapping the chosen segment again clears it, so the last choice is put back."""
    ss = st.session_state
    if not (isinstance(ss.get("val_basis"), str) and ss.get("val_basis") in GROWTH_BASES):
        ss["val_basis"] = ss.get(VAL_BASIS_LAST, VAL_UI_DEFAULTS["val_basis"])


def at_defaults(cfg):
    """True while all six valuation settings in cfg are the defaults."""
    return all(cfg.get(k) == v for k, v in VAL_DEFAULTS.items())


# Version 2.9.1: the sliders that change a number on the page are locked until a switch is turned on, so a thumb that lands on one
# while scrolling a phone changes nothing. The switches keep their state in st.session_state under these keys; off is locked.
VAL_EDIT = "val_edit"          # unlocks the six valuation sliders, the growth-basis switch and the Reset button
LH_EDIT = "lh_edit"            # unlocks the four inputs of the long-horizon what-if
LOCK_LABEL = "Unlock the sliders"
LOCK_WHATIF_LABEL = "Unlock the what-if sliders"
LOCK_HELP = "Off = locked: touching a slider, the growth basis or Reset does nothing, so the numbers cannot change by accident."
LOCK_OFF_TEXT = "Locked. Touching a slider does nothing, so the numbers cannot change by accident. Switch on to adjust them."
LOCK_ON_TEXT = "Unlocked. Switch it off when you have finished, so a stray touch cannot change a number."
MOVE_TEXT = "Move a slider and the three numbers above change when you let go. There is nothing to run again."
LOCK_WHATIF_HELP = "Off = locked: touching these does nothing, so the answer cannot change by accident."
LOCK_WHATIF_OFF_TEXT = "Locked. Touching these does nothing. Switch on to change the years, the growth or the exit P/E."
LOCK_WHATIF_ON_TEXT = "Unlocked. Switch it off when you have finished, so a stray touch cannot change the answer."


def relock():
    """Lock the valuation sliders and the what-if sliders again. A new run, or a company picked from a list, starts locked."""
    for key in (VAL_EDIT, LH_EDIT):
        st.session_state[key] = False


def setting_words(cfg):
    """The six valuation settings in cfg as the page words them, in the order of the sliders: [(slider label, shown value)]."""
    return [("Margin of safety", f"{cfg['mos'] * 100:.0f}%"),
            ("Required annual return", f"{cfg['req_return'] * 100:.0f}%"),
            ("Growth basis", str(cfg["growth_basis"]).split(":")[0]),
            ("Maximum growth assumed", f"{cfg['max_growth'] * 100:.0f}%"),
            ("Target PEG for the exit multiple", f"{cfg['target_peg']:.1f}"),
            ("Maximum exit P/E", f"{cfg['max_pe']:.0f}x")]


def changed_line(cfg):
    """One sentence naming each valuation setting in cfg that is not at its default, with the default beside it. Empty when all six
    are at their defaults."""
    now, was = setting_words(cfg), setting_words(VAL_DEFAULTS)
    parts = [f"{label.lower()} {a} (default {b})" for (label, a), (_, b) in zip(now, was) if a != b]
    if not parts:
        return ""
    return f"Not at the defaults: {', '.join(parts)}. The three numbers above show what each was at the defaults."


def default_scenario(m, fcfg, rates=None):
    """The model at the default slider settings, for the 'was' figures. A required return that a rate link has set stays
    as the link set it, because the slider is not what drives it then."""
    base = {**fcfg, **VAL_DEFAULTS}
    if rates and rates.get("r_linked"):
        base["req_return"] = fcfg["req_return"]
    return forward_model(m, base)[0]


def same_numbers(a, b):
    """True when two model results agree on fair value, entry price and implied return."""
    return all(abs(a[k] - b[k]) <= 1e-9 * max(1.0, abs(a[k])) for k in ("fair", "entry", "implied"))


def exit_pe_driver(m, fwd, cfg):
    """Which input sets the exit P/E: 'today' (the stock's own P/E is already the lowest, so the multiple cannot rise),
    'cap' (the maximum exit P/E), 'floor' (the lowest P/E the PEG rule may give) or 'peg' (target PEG x growth)."""
    peg_pe = cfg["target_peg"] * fwd["g"] * 100
    if m.get("pe_ttm") and m["pe_ttm"] <= fwd["pe_peg"]:
        return "today"
    if cfg["max_pe"] <= max(fwd["min_pe"], peg_pe):
        return "cap"
    if fwd["min_pe"] >= peg_pe:
        return "floor"
    return "peg"


def growth_limits(m, fcfg, fwd):
    """One line for each growth-story slider -> {key: (limiting, text)}. A slider is 'limiting' when one more notch of it
    would change this stock's fair value, entry price or implied return; otherwise moving it up does nothing."""
    t = m.get("ticker") or "this stock"
    limiting = {}
    for key, notch in NOTCH.items():
        up = forward_model(m, {**fcfg, key: fcfg[key] + notch})[0]
        limiting[key] = up is not None and not same_numbers(fwd, up)
    drv, pe_ttm, mult, floor = exit_pe_driver(m, fwd, fcfg), m.get("pe_ttm"), fwd["mult"], fwd["min_pe"]
    text = {}
    if limiting["max_growth"]:
        text["max_growth"] = f"Limiting {t}: its {fwd['g_raw'] * 100:.1f}% growth is cut to this cap"
    elif fwd["g_raw"] < 0:
        text["max_growth"] = f"Not limiting {t}: its growth is below zero, so the model uses 0%"
    else:
        text["max_growth"] = f"Not limiting {t}: it grows {fwd['g_raw'] * 100:.1f}%, within this cap"
    if limiting["target_peg"]:
        text["target_peg"] = (f"Limiting {t}: sets its exit P/E at {mult:.1f}x" if drv == "peg" else
                              f"Limiting {t}: its exit P/E is held at the {floor:.0f}x floor, and a higher PEG would lift it")
    elif drv == "today":
        text["target_peg"] = f"Not limiting {t}: its P/E can't rise above {pe_ttm:.1f}x"
    elif drv == "cap":
        text["target_peg"] = f"Not limiting {t}: the {fcfg['max_pe']:.0f}x cap on the exit P/E comes first"
    elif drv == "floor":
        if fwd["g"] <= 0:
            text["target_peg"] = f"Not limiting {t}: its growth is 0%, so its exit P/E sits on the {floor:.0f}x floor"
        else:
            lift = (math.floor(floor / (fwd["g"] * 100) * 10) + 1) / 10      # the lowest PEG, in steps of 0.1, that clears the floor
            text["target_peg"] = (f"Not limiting {t}: its exit P/E sits on the {floor:.0f}x floor (a PEG of {lift:.1f} or more would lift it)"
                                  if lift <= VAL_RANGES["val_peg"][1] + 1e-9 else
                                  f"Not limiting {t}: its exit P/E sits on the {floor:.0f}x floor, and no PEG on the slider would lift it")
    else:
        text["target_peg"] = f"Not limiting {t}: a higher PEG changes nothing here"
    if limiting["max_pe"]:
        text["max_pe"] = f"Limiting {t}: caps its exit P/E at {fcfg['max_pe']:.0f}x"
    elif drv == "today":
        text["max_pe"] = f"Not limiting {t}: its P/E ({pe_ttm:.1f}x) is below this"
    elif drv == "peg":
        text["max_pe"] = f"Not limiting {t}: its PEG sets the exit P/E at {mult:.1f}x, below this"
    elif drv == "floor":
        text["max_pe"] = f"Not limiting {t}: the {floor:.0f}x floor sets its exit P/E, below this"
    else:
        text["max_pe"] = f"Not limiting {t}: a higher cap changes nothing here"
    return {k: (limiting[k], text[k]) for k in NOTCH}


def basis_note(m, fcfg):
    """A line when the three growth bases give this stock the same numbers (so the switch cannot matter), else None."""
    results = [forward_model(m, {**fcfg, "growth_basis": name})[0] for name in GROWTH_BASES]
    if any(r is None for r in results):
        return None
    if all(same_numbers(results[0], r) for r in results[1:]):
        return f"No effect on {m.get('ticker') or 'this stock'}: all three choices give the same growth"
    return None


def scenario_view(m, fwd, base, at_default):
    """The words of the pinned strip. 'base' is the model at the default settings. Each tile says what its number was
    there, or 'no change' when the sliders did not move it."""
    s = m["sym"]

    def sub(live, was, fmt):
        if at_default:
            return "at default"
        if was is None:
            return ""
        return "no change" if fmt(live) == fmt(was) else f"was {fmt(was)}"

    price, ret = (lambda v: fmt_price(v, s)), (lambda v: f"{v * 100:+.1f}%")
    gap = (m["price"] / fwd["entry"] - 1) * 100
    where = ("at the model entry price" if abs(gap) < 0.05
             else f"{abs(gap):.1f}% {'above' if gap > 0 else 'below'} the model entry price")
    who = m.get("ticker") or m.get("name") or "The stock"
    return {
        "tiles": [("Entry price", price(fwd["entry"]), "", sub(fwd["entry"], base and base["entry"], price)),
                  ("Fair value", price(fwd["fair"]), "", sub(fwd["fair"], base and base["fair"], price)),
                  ("Implied return", ret(fwd["implied"]), "/yr", sub(fwd["implied"], base and base["implied"], ret))],
        "who": f"{who} at {price(m['price'])} is", "where": where,
        "need": f"Model return {ret(fwd['implied'])} a year vs {fmt_rate(fwd['req_return'])} required",
    }


def scenario_html(view):
    """The pinned strip as one HTML block: three number tiles, where the price stands against the entry price, the model's
    return against the one required and, when it is given, the growth the price needs."""
    tiles = "".join(
        f'<div class="sa-tile{" sa-xlong" if len(value) >= 10 else " sa-long" if len(value) >= 9 else ""}">'
        f'<div class="sa-tl">{h(label)}</div><div class="sa-tv">{h(value)}'
        + (f"<small>{h(unit)}</small>" if unit else "") + "</div>"
        + (f'<div class="sa-ts">{h(sub)}</div>' if sub else "") + "</div>"
        for label, value, unit, sub in view["tiles"])
    return (f'<div class="sa-live"><div class="sa-tiles sa-three">{tiles}</div>'
            f'<div class="sa-lst">{h(view["who"])} <b>{h(view["where"])}</b></div>'
            f'<div class="sa-lst2">{h(view["need"])}</div>'
            + (f'<div class="sa-lst2">{h(view["priced"])}</div>' if view.get("priced") else "") + "</div>")


def chip_html(text, limiting=False):
    """A small grey note under a slider. It turns teal when the slider is what is limiting this stock."""
    return f'<div class="sa-chip{" sa-on" if limiting else ""}">{h(text)}</div>'


def stress_inputs(snap, m):
    """Extra figures the stress tests need from the annual statements. Missing -> None, never a default."""
    inc, bal, cf = snap["income"], snap["balance"], snap["cashflow"]
    rev_pts = stmt_series(inc, "Total Revenue", "Operating Revenue")
    ebit_pts = stmt_series(inc, "EBIT", "Operating Income")
    int_pts = stmt_series(inc, "Interest Expense", "Interest Expense Non Operating")
    gm_pts = margin_series(stmt_series(inc, "Gross Profit"), rev_pts)
    fcf_pts = fcf_series(cf)
    return {
        "ebit": ebit_pts[-1][1] if ebit_pts else None,
        "interest": abs(int_pts[-1][1]) if int_pts else None,
        "debt": coalesce(latest(bal, "Total Debt"), m["total_debt"]),
        "debt_due": coalesce(latest(bal, "Current Debt And Capital Lease Obligation"), latest(bal, "Current Debt")),
        "cash": coalesce(latest(bal, "Cash Cash Equivalents And Short Term Investments", "Cash And Cash Equivalents"),
                         m["cash"]),
        "fcf": fcf_pts[-1][1] if fcf_pts else None,
        "ebit_series": ebit_pts[-4:],
        "margin_series": margin_series(ebit_pts, rev_pts)[-4:],
        "gm_n": len(gm_pts),
    }


def stress_row(name, status, reading, detail):
    return {"name": name, "status": status, "reading": reading, "detail": detail}


def cover_status(c):
    return "risk" if c < COVER_RISK else "watch" if c < COVER_WATCH else "ok"


def stress_tests(m, si, shock, reg_level="Not assessed", reg_note=""):
    """Information-only tests of how a business copes with higher rates, a debt wall, a downturn and inflation.
    They never touch the score, the label or the safety gates. -> list of {name, status, reading, detail};
    status is ok / watch / risk / na."""
    fs = m["fin_sym"]
    si = si or {}
    rows = []
    ebit, interest, debt, due = si.get("ebit"), si.get("interest"), si.get("debt"), si.get("debt_due")
    if due is not None and debt is not None:
        due = min(max(due, 0.0), debt)

    # 1. Interest cover if rates rise ------------------------------------------------------------------
    name = f"Interest cover if rates rise {shock * 100:.1f} pts"
    how = ("Extra interest = the rate rise x the debt that reprices. The 'refinanced' case covers only debt due within "
           "a year. The 'all debt' case is an upper bound, because fixed-rate bonds do not reprice and Yahoo does not "
           "split fixed from floating debt. Uses the latest annual EBIT and interest expense, like pillar 2.3. Cut-offs "
           f"match the coverage gates: under {COVER_WATCH:.0f}x is watch, under {COVER_RISK:.1f}x is risk.")
    if debt is not None and debt <= 0:
        rows.append(stress_row(name, "ok", "No debt", "No borrowings on the latest balance sheet, so higher rates do "
                                                      "not raise interest costs directly."))
    elif ebit is None or not interest or debt is None:
        rows.append(stress_row(name, "na", "n/a", "Needs EBIT, interest expense and total debt from the latest annual filing."))
    else:
        base = ebit / interest
        cover_all = ebit / (interest + shock * debt)
        if due is not None:
            cover_due = ebit / (interest + shock * due)
            status = cover_status(cover_due)
            if status == "ok" and cover_all < COVER_RISK:
                status = "watch"
            reading = (f"{base:.1f}x today. {cover_due:.1f}x if the debt due within a year is refinanced at the higher "
                       f"rate. {cover_all:.1f}x if all debt reprices.")
        else:
            status = cover_status(cover_all)
            status = "watch" if status == "risk" else status
            reading = f"{base:.1f}x today. {cover_all:.1f}x if all debt reprices (debt due within a year is not reported)."
        rows.append(stress_row(name, status, reading, how))

    # 2. Debt due within a year ------------------------------------------------------------------------
    name = "Debt due within a year"
    cash, fcf = si.get("cash"), si.get("fcf")
    if due is None:
        rows.append(stress_row(name, "na", "n/a", "The latest annual balance sheet does not report current debt."))
    elif due <= 0:
        rows.append(stress_row(name, "ok", "None due", "No debt falls due within a year on the latest annual balance sheet."))
    elif cash is None:
        rows.append(stress_row(name, "na", f"{fmt_big(due, fs)} due; cash not reported",
                               "Needs cash and short-term investments from the latest annual balance sheet."))
    else:
        share = f" ({due / debt:.0%} of total debt)" if debt else ""
        by_cash = cash / due
        by_flow = (cash + max(fcf or 0.0, 0.0)) / due
        status = "ok" if by_cash >= 1 else "watch" if by_flow >= 1 else "risk"
        reading = f"{fmt_big(due, fs)} due{share}. Cash and short-term investments cover it {by_cash:.1f}x"
        reading += f", or {by_flow:.1f}x with a year of free cash flow." if by_cash < 1 else "."
        rows.append(stress_row(name, status, reading,
                               "Green: cash alone covers it. Yellow: cash plus a year of free cash flow covers it. "
                               "Red: it would need refinancing or new funding. Uses the latest annual filing."))

    # 3. Earnings cyclicality --------------------------------------------------------------------------
    name = "Earnings cyclicality"
    es, ms = si.get("ebit_series") or [], si.get("margin_series") or []
    detail = (f"Worst year-over-year change in operating income (watch at {CYC_DROP_WATCH * 100:.0f}% or worse, risk at "
              f"{CYC_DROP_RISK * 100:.0f}% or worse) and the largest fall in operating margin from an earlier peak "
              f"(watch at {CYC_RANGE_WATCH * 100:.0f} pts, risk at {CYC_RANGE_RISK * 100:.0f} pts). Rising profits never "
              "count against a company. Annual filings only, so this is a short window and may miss a full cycle.")
    if len(es) < 3:
        rows.append(stress_row(name, "na", "n/a", "Needs three or more annual filings of operating income."))
    else:
        drops = [max(b / a - 1, -1.0) for (_, a), (_, b) in zip(es, es[1:]) if a > 0]
        worst = min(drops) if drops else None
        fall = None
        if len(ms) >= 3:
            peak, fall = ms[0][1], 0.0
            for _, v in ms:
                peak = max(peak, v)
                fall = max(fall, peak - v)
        if worst is None and fall is None:
            rows.append(stress_row(name, "na", "n/a", "Operating income was not positive in the earlier filings, so "
                                                      "year-over-year changes are not meaningful."))
        else:
            risk = (worst is not None and worst <= CYC_DROP_RISK) or (fall is not None and fall >= CYC_RANGE_RISK)
            watch = (worst is not None and worst <= CYC_DROP_WATCH) or (fall is not None and fall >= CYC_RANGE_WATCH)
            parts = []
            if worst is not None:
                parts.append(f"Worst year-over-year change in operating income {worst * 100:+.0f}%")
            if fall is not None:
                parts.append(f"Largest fall in operating margin from a peak {fall * 100:.1f} pts")
            rows.append(stress_row(name, "risk" if risk else "watch" if watch else "ok",
                                   ". ".join(parts) + f" ({len(es)} annual filings).", detail))

    # 4. Pricing power ---------------------------------------------------------------------------------
    name = "Pricing power (gross margin)"
    gm, trend = m.get("gross_margin"), m.get("gm_trend_pp")
    if gm is None:
        rows.append(stress_row(name, "na", "n/a", "Needs a gross-profit line, which banks and some service companies do not report."))
    elif trend is None:
        rows.append(stress_row(name, "na", f"Gross margin {gm * 100:.1f}%. Trend n/a.",
                               "Needs three or more annual filings that report gross profit."))
    else:
        status = "ok" if trend >= -1 else "watch" if trend >= -4 else "risk"
        span = si.get("gm_n") or "the available"
        rows.append(stress_row(name, status, f"Gross margin {gm * 100:.1f}%, {trend:+.1f} pts across {span} annual filings.",
                               "A company that can pass on higher costs keeps its gross margin when inflation rises. "
                               "Same cut-offs as pillar 1.2: a change of -1 pt or better is fine, worse than -4 pts is a weak spot."))

    # 5. Regulation and policy: entered by you, never scored ------------------------------------------------
    name = "Regulation and policy (your view)"
    level = reg_level if reg_level in ("Low", "Moderate", "High") else "Not assessed"
    note = (reg_note or "").strip()
    rows.append(stress_row(name, {"Low": "ok", "Moderate": "watch", "High": "risk"}.get(level, "na"),
                           level + (f": {note}" if note else "."),
                           "You set this under Settings (Macro tab). The app cannot read new laws or rulings, so it does not score "
                           "regulation. Check filings and news for the company's sector and countries."))
    return rows


# ══════════════════════════════════════════════════════════════════════════════
# 5d. VALUATION VIEWS  (version 2.7: three more readings of the same model; display only)
# ══════════════════════════════════════════════════════════════════════════════
# They sit in the Valuation tab under the live panel and are worked out from the same settings the sliders hold. None of them
# feeds a score, a label, a gate or the entry price, forward_model above is not touched, and they fetch nothing.
PRICED_G_MAX = 1.0             # the search for the growth a price needs stops at 100% a year
SPREAD_CASES = (("Bear", 0.5, 0.8), ("Base", 1.0, 1.0), ("Bull", 1.5, 1.2))   # name, growth x, exit P/E x
LH_YEARS = (3, 5, 7, 10)       # the long-horizon what-if: the numbers of years you can pick
LH_UI_DEFAULTS = {"lh_years": 5, "lh_g0": 25, "lh_gt": 8, "lh_pe": 20}
LH_RANGES = {"lh_g0": (0, 80), "lh_gt": (0, 20), "lh_pe": (8, 45)}


def two_year_case(m, cfg, g, pe_x=1.0):
    """forward_model's two-year path for a chosen growth rate g, with no cap on g (the caller decides what g is). pe_x scales
    the exit P/E, and the result stays inside the stock's own P/E and the Maximum exit P/E, so a scale above 1 only lifts a
    multiple that the PEG rule was holding down. With the model's own growth and pe_x = 1 it gives forward_model's numbers."""
    eps0, price = m["eps_ttm"], m["price"]
    floor = cfg.get("min_pe", MIN_PE)
    pe_peg = min(cfg["max_pe"], max(floor, cfg["target_peg"] * g * 100))
    top = min(cfg["max_pe"], m["pe_ttm"]) if m["pe_ttm"] else cfg["max_pe"]
    mult = min((min(m["pe_ttm"], pe_peg) if m["pe_ttm"] else pe_peg) * pe_x, top)
    eps1 = eps0 * (1 + g)
    eps2 = eps1 * (1 + g * EPS_GROWTH_FADE)
    p2 = eps2 * mult
    fair = p2 / (1 + cfg["req_return"]) ** 2
    return {"g": g, "mult": mult, "eps": [eps0, eps1, eps2], "p2": p2, "fair": fair, "entry": fair * (1 - cfg["mos"]),
            "implied": (p2 / price) ** 0.5 - 1}


def solve_growth(fair_at, price):
    """The smallest growth between 0 and PRICED_G_MAX at which fair_at(g) reaches price, for a fair_at that never falls as g
    rises -> {"status": 'found', 'g': the growth} or {"status": 'covered' (met with no growth at all) or 'above' (not met even
    at PRICED_G_MAX), 'g': None}."""
    if fair_at(0.0) >= price:
        return {"status": "covered", "g": None}
    if fair_at(PRICED_G_MAX) < price:
        return {"status": "above", "g": None}
    lo, hi = 0.0, PRICED_G_MAX
    for _ in range(60):
        mid = (lo + hi) / 2
        if fair_at(mid) < price:
            lo = mid
        else:
            hi = mid
    return {"status": "found", "g": (lo + hi) / 2}


def priced_in_growth(m, cfg):
    """The yearly growth the two-year model needs for today's price to be its fair value, which is the growth at which its
    return equals the required return. The multiple rules are the model's own and the growth cap does not apply."""
    return solve_growth(lambda g: two_year_case(m, cfg, g)["fair"], m["price"])


def priced_line(m, cfg, fwd):
    """The one line in the pinned strip: the growth the price needs against the growth the model used."""
    used = f"{fwd['g'] * 100:.1f}%"
    got = priced_in_growth(m, cfg)
    if got["status"] == "found":
        return f"Price needs about {got['g'] * 100:.1f}% growth a year; model used {used}"
    if got["status"] == "above":
        return f"Price needs over {PRICED_G_MAX * 100:.0f}% growth a year; model used {used}"
    return f"Price is met even with no growth; model used {used}"


def priced_note(m, cfg, fwd):
    """The sentence under the sliders that says the same thing in full."""
    got = priced_in_growth(m, cfg)
    used = f"{fwd['g'] * 100:.1f}%"
    before = ("" if abs(fwd["g"] - fwd["g_raw"]) < 1e-12 else
              f" ({fwd['g_raw'] * 100:.1f}% before the 0% floor)" if fwd["g_raw"] < 0 else
              f" ({fwd['g_raw'] * 100:.1f}% before the cap)")
    if got["status"] == "found":
        return (f"What the price needs: about {got['g'] * 100:.1f}% growth a year, against the {used} the model used{before}. "
                f"At that growth the model's fair value equals today's price, so its return would be exactly the "
                f"{fmt_rate(cfg['req_return'])} a year you require. The growth cap does not apply to this figure and the exit "
                "P/E keeps to the same limits, so a number above the cap is what the price asks you to believe.")
    if got["status"] == "above":
        return (f"What the price needs: more than {PRICED_G_MAX * 100:.0f}% growth a year. At that rate the model's fair value is "
                f"still below today's price, with the exit P/E kept inside the stock's own P/E and the Maximum exit P/E. "
                f"The model used {used}{before}.")
    return (f"What the price needs: no growth at all. With earnings flat the model's fair value is already at or above today's "
            f"price. The model used {used}{before}.")


def spread_cases(m, cfg, fwd):
    """Bear, base and bull: the growth the model used scaled by each case's growth factor and its exit P/E by the case's
    P/E factor. The base case is the model as set."""
    return [dict(two_year_case(m, cfg, fwd["g"] * gx, px), name=name, g_x=gx, pe_x=px) for name, gx, px in SPREAD_CASES]


def spread_note():
    """What the three cases are, worked out from SPREAD_CASES so that the words cannot drift from the numbers."""
    (_, bear_g, bear_p), _, (_, bull_g, bull_p) = SPREAD_CASES
    return (f"Bear: growth x {bear_g:g} and exit P/E x {bear_p:g}. Bull: growth x {bull_g:g} and exit P/E x {bull_p:g}, but never "
            "above the stock's own P/E or the Maximum exit P/E, so a stock already at one of those limits gains only from the "
            "growth. Both scale the growth the model used, so the bull case can go past the growth cap. They are "
            "illustrations of what you would have to believe, not forecasts.")


def rng_tiles_html(tiles):
    """Three tiles in a row, each a label, a value and some small lines under it, as one clean line of HTML. It is not the
    pinned strip: it never carries the class that pins."""
    out = []
    for label, value, lines in tiles:
        klass = " sa-xlong" if len(value) >= 10 else " sa-long" if len(value) >= 9 else ""
        out.append(f'<div class="sa-tile{klass}"><div class="sa-tl">{h(label)}</div><div class="sa-tv">{h(value)}</div>'
                   + "".join(f'<div class="sa-ts">{h(x)}</div>' for x in lines) + "</div>")
    return f'<div class="sa-rng"><div class="sa-tiles sa-three">{"".join(out)}</div></div>'


def spread_html(cases, sym):
    """Bear, base and bull as three tiles: the fair value, then the entry price, the return a year and the two assumptions."""
    return rng_tiles_html([
        (f"{c['name']} fair value", fmt_price(c["fair"], sym),
         [f"entry {fmt_price(c['entry'], sym)}", f"return {fmt_ret(c['implied'])}/yr", f"growth {c['g'] * 100:.1f}%",
          f"exit P/E {c['mult']:.1f}x"]) for c in cases])


def lh_settings(ui):
    """The what-if's four inputs as the model reads them: years, year-1 growth and last-year growth as fractions, and the exit
    P/E. Anything missing, non-numeric or outside its slider's range falls back to the default or to the nearest end."""
    def num(key):
        lo, hi = LH_RANGES[key]
        try:
            v = float(ui.get(key, LH_UI_DEFAULTS[key]))
        except (TypeError, ValueError, OverflowError):
            v = float(LH_UI_DEFAULTS[key])
        if not math.isfinite(v):
            v = float(LH_UI_DEFAULTS[key])
        return min(max(round(v), lo), hi)

    asked = ui.get("lh_years")
    years = next((y for y in LH_YEARS if isinstance(asked, (int, float)) and not isinstance(asked, bool) and y == asked),
                 LH_UI_DEFAULTS["lh_years"])
    return {"years": years, "g0": num("lh_g0") / 100, "gt": num("lh_gt") / 100, "pe": float(num("lh_pe"))}


def horizon_case(m, cfg, years, g0, gt, pe):
    """Earnings per share grow by g0 in year 1, then by a rate that moves in a straight line to gt in the last year. After
    `years` years the shares are priced at pe times EPS, and that price is brought back at the required return."""
    path = [m["eps_ttm"]]
    for t in range(1, years + 1):
        path.append(path[-1] * (1 + g0 + (gt - g0) * (t - 1) / max(years - 1, 1)))
    p_end = path[-1] * pe
    fair = p_end / (1 + cfg["req_return"]) ** years
    return {"years": years, "g0": g0, "gt": gt, "pe": pe, "eps": path, "p_end": p_end, "fair": fair,
            "entry": fair * (1 - cfg["mos"]), "implied": (p_end / m["price"]) ** (1.0 / years) - 1}


def horizon_needed_growth(m, cfg, years, gt, pe):
    """The growth in year 1 that makes the what-if's fair value equal today's price, the other inputs held."""
    return solve_growth(lambda g: horizon_case(m, cfg, years, g, gt, pe)["fair"], m["price"])


def horizon_notes(m, fwd, cfg, case, need):
    """The lines under the what-if's three tiles."""
    s, t = m["sym"], m.get("ticker") or "this stock"
    years = case["years"]
    lines = [f"Earnings per share go from {fmt_price(case['eps'][0], s)} to {fmt_price(case['eps'][-1], s)} in {years} years: "
             f"{case['g0'] * 100:.0f}% growth in year 1, in a straight line to {case['gt'] * 100:.0f}% in year {years}. At "
             f"{case['pe']:.0f}x that is {fmt_price(case['p_end'], s)} a share, brought back at your "
             f"{fmt_rate(cfg['req_return'])} required return."]
    if need["status"] == "found":
        lines.append(f"What the price needs: with the same last-year growth and exit P/E, about {need['g'] * 100:.1f}% growth in "
                     f"year 1 would make the fair value equal today's price (you set {case['g0'] * 100:.0f}%).")
    elif need["status"] == "above":
        lines.append(f"What the price needs: more than {PRICED_G_MAX * 100:.0f}% growth in year 1, with the same last-year "
                     "growth and exit P/E.")
    else:
        lines.append("What the price needs: no growth at all in year 1, with the same last-year growth and exit P/E.")
    pe_now = m.get("pe_ttm")
    if pe_now and case["pe"] > pe_now:
        lines.append(f"This case assumes the P/E rises to {case['pe']:.0f}x from today's {pe_now:.1f}x. The model itself never lets it rise.")
    lines.append(f"For reference, {t} grew revenue {fmt_pct(m.get('rev_cagr'))} and profit {fmt_pct(m.get('ni_cagr'))} a year in "
                 f"the past, and the two-year model used {fwd['g'] * 100:.1f}%.")
    return lines


# ══════════════════════════════════════════════════════════════════════════════
# 5e. LOOK-BACK  (version 2.8: one company's own track record, in hindsight; display only)
# ══════════════════════════════════════════════════════════════════════════════
# For each of the last few fiscal year-ends it sets what the price needed then (the two-year model, with your settings, applied to that year-end's
# price and that year's EPS) beside what the earnings did over the next one or two years, and shows the P/E of that old price on the EPS that
# came later. It is hindsight on one company. Nothing in it feeds a score, a label, a gate or the entry price, forward_model above is not
# touched, and the only new request is Yahoo's daily price history, which is made only when the box in the panel is ticked.
LB_PERIOD = "10y"              # price history asked for: Yahoo's annual statements go back about four years, so this is more than enough
LB_PRICE_SLACK_DAYS = 10       # a year-end price is the last close up to this many days before the period end (it may fall on a weekend)
LB_MAX_ROWS = 3                # year-ends shown: the latest ones that have a later year to look at
LB_BIG_SPLIT = math.log(1.8)   # a split must move the share count by at least this much (natural log) before the numbers can tell
                               # whether Yahoo's old EPS already allows for it
LB_TINY_SPLIT = math.log(1.1)  # a split that moves the share count by less than this (a 5% stock dividend, say) is ignored
LB_BASIS_TOL = 0.35            # how far the share count that net income / EPS implies may sit from either reading (natural log) before the
                               # answer is "cannot tell"
LB_BASIS_MARGIN = 0.10         # and the nearer reading must be nearer than the other by at least this much (natural log), or it is "cannot tell"
LB_VERDICT_PP = 0.03           # growth within this many percentage points of what the price needed counts as "about as fast"
LB_EPS_ROWS = ("Diluted EPS", "Basic EPS")
LB_NI_ROWS = ("Diluted NI Availto Com Stockholders", "Net Income Common Stockholders", "Net Income")
LB_CF_NI_ROWS = ("Net Income From Continuing Operations",)   # the cash-flow statement's own net income: a second place to find it
LB_MIN_YEARS = 2               # fewer annual figures than this cannot be looked back on
LB_SHARES_BAND = 2.0           # today's share count may be up to this many times above or below the count Yahoo's trailing EPS is on (trailing net
                               # income over trailing EPS) before it is judged to be the wrong count and not used to work out an EPS
LB_ASK = "Load the look-back (asks Yahoo once more, for the price history)"
LB_INTRO = ("One company's own track record, in hindsight. For each recent year-end it shows the P/E then, the same price on the EPS that "
            "came one and two years later, the growth the model needed at that price against the growth that came, and what the price "
            "really did over those years. It is not a forecast and it changes no score or entry price.")
LB_HOW = ("How to read it: the first P/E is that year-end's price on that year's EPS. The second is the same price on the EPS that came "
          "later: a big fall means the earnings grew into the price, and a small fall or a rise means they did not. Needed is what the "
          "model asks of EPS growth at that price, with your current settings, as a yearly average over the years compared. The model never "
          "lets the P/E expand and holds it to your Maximum exit P/E, so it asks a lot of a stock that was expensive.")
LB_LIMITS = ("Prices are the last close of each fiscal year, with dividends not added back. EPS is Yahoo's annual diluted EPS, one-off gains "
             "and losses included. Yahoo's free data holds only about four years of annual figures, so it cannot look back further. A stock "
             "split can throw old per-share figures off: where the app cannot tell which share count they are on, it says it can't check.")
LB_PRICE_NOTE = ("The price lines show what the price really did after each year-end, where the lines above hold the old price fixed. "
                 "A price change is the EPS change times the P/E change: a gain bigger than the EPS growth means the P/E rose, and a smaller "
                 "one that it fell. These P/Es are each year-end's own price on that year's EPS.")
LB_SMALL = "A few year-ends are a small sample, and one company's past says nothing certain about what comes next."
LB_DERIVED = ("Yahoo sent too little earnings-per-share history for this company (the look-back needs two years), so EPS here is net income "
              "divided by today's share count. That ignores buybacks and new shares since, so the growth is approximate.")
LB_DERIVED_CF = " The net income is the cash-flow statement's, because the income statement had none."
LB_LIMITS_NI = ("Prices are the last close of each fiscal year, with dividends not added back. Net income is as Yahoo reports it, one-off gains "
                "and losses included. Yahoo's free data holds only about four years of annual figures, so it cannot look back further. "
                "EPS is on today's share count, so a stock split cannot throw it off.")
LB_RETRY = "The app keeps Yahoo's answers for an hour, so try again later, or reboot the app from Manage app to clear them."


def _yahoo_prices_and_splits(symbol, period):
    """Daily closes and stock splits of a Yahoo symbol -> {"closes": [(date, close)], "splits": [(date, ratio)]}, oldest first. The closes
    are adjusted for splits and not for dividends (auto_adjust=False), and a ratio is shares after per share before (a 4-for-1 split is 4,
    a 1-for-10 reverse split is 0.1). Raises DataError when there are no closes."""
    hist = yf.Ticker(symbol).history(period=period, auto_adjust=False)
    if not isinstance(hist, pd.DataFrame) or hist.empty or "Close" not in hist.columns:
        raise DataError(f"Yahoo returned no price history for {symbol}.")
    closes = pd.to_numeric(hist["Close"], errors="coerce").dropna()
    pts = [(pd.Timestamp(idx).strftime("%Y-%m-%d"), float(v)) for idx, v in closes.items() if math.isfinite(v) and v > 0]
    if not pts:
        raise DataError(f"Yahoo returned no usable closes for {symbol}.")
    splits = []
    if "Stock Splits" in hist.columns:
        raw = pd.to_numeric(hist["Stock Splits"], errors="coerce").dropna()
        splits = [(pd.Timestamp(idx).strftime("%Y-%m-%d"), float(v)) for idx, v in raw.items() if math.isfinite(v) and v > 0 and v != 1.0]
    return {"closes": pts, "splits": splits}


@st.cache_data(ttl=CTX_TTL, max_entries=16, show_spinner=False)
def fetch_lookback_history(symbol: str) -> dict:
    """Ten years of daily closes and the stock splits for the look-back. Raises, and so is not cached, when Yahoo has nothing."""
    return _yahoo_prices_and_splits(symbol, LB_PERIOD)


def _lookback_shares(info, m):
    """Today's share count: Yahoo's own (shares outstanding, else its implied count), else market cap over price. None when there is none."""
    shares = next((v for v in (num(info.get(k)) for k in ("sharesOutstanding", "impliedSharesOutstanding")) if v and v > 0), None)
    if shares is None and m.get("market_cap") and m.get("price"):
        shares = m["market_cap"] / m["price"]
    return shares


def share_count_fits(shares, m):
    """Whether today's share count agrees, within a factor of LB_SHARES_BAND, with the count Yahoo's own trailing EPS is on (trailing net
    income over trailing EPS): True or False, and None when a figure is missing or not positive, so there is nothing to compare."""
    eps, ni = m.get("eps_ttm"), m.get("ni_ttm")
    if not (shares and shares > 0 and eps and eps > 0 and ni and ni > 0):
        return None
    return 1 / LB_SHARES_BAND <= shares * eps / ni <= LB_SHARES_BAND


def lookback_derived_eps(ni, shares, m):
    """Annual EPS worked out as net income over today's share count -> {period end: EPS}. It is on today's count by construction, so a stock
    split cannot throw it off, and it ignores buybacks and new shares since. Empty when there is no net income or share count, or when the
    share count does not fit Yahoo's own trailing EPS (a second share class or an ADR ratio would put every figure far out)."""
    if not ni or not shares or shares <= 0 or share_count_fits(shares, m) is False:
        return {}
    return {day: v / shares for day, v in ni.items()}


def lookback_source(snap, m):
    """What the look-back needs from the snapshot, as plain numbers, with nothing fetched: each annual period's EPS and net income by period
    end, and today's share count. The EPS is Yahoo's when it sent at least LB_MIN_YEARS years of it. When it did not (Yahoo sent none for
    Nvidia), it is net income over today's share count, from the income statement or else the cash-flow statement, and the source says so:
    "eps_from" is "ni_shares" and "ni_from" names the statement. None when there is no annual EPS and none can be worked out."""
    inc, info = snap.get("income"), snap.get("info") or {}
    eps = _by_day(inc, *LB_EPS_ROWS)
    shares = _lookback_shares(info, m)
    src = {"eps": eps, "ni": _by_day(inc, *LB_NI_ROWS), "shares": shares}
    if len(eps) >= LB_MIN_YEARS:
        return src
    ni, ni_from = src["ni"], "income statement"
    if len(ni) < LB_MIN_YEARS:
        cash_ni = _by_day(snap.get("cashflow"), *LB_CF_NI_ROWS)
        if len(cash_ni) > len(ni):
            ni, ni_from = cash_ni, "cash-flow statement"
    derived = lookback_derived_eps(ni, shares, m)
    if len(derived) >= LB_MIN_YEARS:
        return {"eps": derived, "ni": ni, "shares": shares, "eps_from": "ni_shares", "ni_from": ni_from}
    return src if eps else None


def lookback_facts(snap, m):
    """What Yahoo's yearly statements held, for the sentence that says why there is nothing to look back on: the years of figures in the
    income statement (a count, and the first and last period end), the years of EPS and of net income (income statement and cash-flow
    statement apart), the share count, and whether it fits Yahoo's own trailing EPS (True, False or None)."""
    inc, info = snap.get("income"), snap.get("info") or {}
    days = set()
    if isinstance(inc, pd.DataFrame) and not inc.empty:
        for col, has in zip(inc.columns, inc.notna().any(axis=0).tolist()):
            if has:
                days.add(_iso_day(col))
    days.discard("")
    days = sorted(days)
    shares = _lookback_shares(info, m)
    return {"years": len(days), "first": days[0] if days else "", "last": days[-1] if days else "",
            "eps": len(_by_day(inc, *LB_EPS_ROWS)), "ni": len(_by_day(inc, *LB_NI_ROWS)),
            "cf_ni": len(_by_day(snap.get("cashflow"), *LB_CF_NI_ROWS)), "shares": shares, "fits": share_count_fits(shares, m)}


def split_factor(splits, day):
    """How many of today's shares one share of `day` became, from the splits after that day (a 4-for-1 split is 4, a 1-for-10 reverse
    split is 0.1); 1.0 when there were none."""
    f = 1.0
    for d, ratio in splits:
        if d > day and isinstance(ratio, (int, float)) and math.isfinite(ratio) and ratio > 0:
            f *= ratio
    return f


def split_text(factor):
    """A split factor in words: 4.0 -> '4-for-1', 0.1 -> '1-for-10'."""
    return f"{factor:g}-for-1" if factor >= 1 else f"1-for-{1 / factor:g}"


def eps_basis(eps, ni, shares, factor):
    """Which share count an old annual EPS from Yahoo is on, after a split of this factor since then: 'adjusted' (today's count: Yahoo
    has already allowed for the split) or 'reported' (the count of that day, so it has to be divided by the factor). The judge is the
    share count that net income / EPS implies. It matches today's count when the EPS is adjusted, and today's count divided by the factor
    when it is not. None when there is no net income or share count to judge by, when the split is too small for the two readings to be
    told apart, when the implied count fits neither, or when it sits too near the middle between them for either to be trusted."""
    if not (eps and ni and shares and factor) or eps <= 0 or ni <= 0 or shares <= 0 or factor <= 0:
        return None
    if abs(math.log(factor)) < LB_BIG_SPLIT:
        return None
    q = ni / eps / shares
    if not (math.isfinite(q) and q > 0 and math.isfinite(q * factor) and q * factor > 0):
        return None
    near_adjusted, near_reported = abs(math.log(q)), abs(math.log(q * factor))
    if min(near_adjusted, near_reported) > LB_BASIS_TOL or abs(near_adjusted - near_reported) < LB_BASIS_MARGIN:
        return None
    return "adjusted" if near_adjusted < near_reported else "reported"


def lookback_eps(src, splits):
    """Each annual EPS of the source on today's share count -> {period end: {"eps", "how", "why", "factor"}}. "how" is 'plain' (no split of
    note came after the period end, or the EPS is a loss, which is a loss on any share count, or the EPS was worked out from net income
    over today's share count), 'adjusted' (Yahoo has already put it on today's count) or 'reported' (it was per the shares of the day, so it
    is divided by the split factor). When a split came and the numbers cannot say which, "eps" is None and "why" says so."""
    out = {}
    derived = src.get("eps_from") == "ni_shares"
    for day, eps in sorted(src["eps"].items()):
        f = split_factor(splits, day)
        cell = {"eps": None, "how": None, "why": "", "factor": f}
        if eps <= 0 or derived:
            cell.update(eps=eps, how="plain")
        elif not 1e-9 < f < 1e9:
            cell["why"] = "Yahoo's stock-split history for this company is not usable, so older per-share figures cannot be put on today's share count."
        elif abs(math.log(f)) < LB_TINY_SPLIT:
            cell.update(eps=eps, how="plain")
        else:
            how = eps_basis(eps, src["ni"].get(day), src.get("shares"), f)
            if how == "adjusted":
                cell.update(eps=eps, how=how)
            elif how == "reported":
                cell.update(eps=eps / f, how=how)
            else:
                cell["why"] = (f"A {split_text(f)} stock split came after that year, and Yahoo's older per-share figures could not be put "
                               "on today's share count with confidence.")
        out[day] = cell
    return out


def next_year(days, day):
    """The period end about a year after `day`, or None. A missing year is never bridged."""
    later = [x for x in days if x > day]
    if not later:
        return None
    n = min(later)
    return n if ALLOC_GAP_DAYS[0] <= _days_between(day, n) <= ALLOC_GAP_DAYS[1] else None


def price_on(closes_by_day, day, slack=LB_PRICE_SLACK_DAYS):
    """(date, close) of the last close on `day` or up to `slack` days before it, or None when there is none."""
    t = datetime.fromisoformat(day)
    for k in range(slack + 1):
        d = (t - timedelta(days=k)).strftime("%Y-%m-%d")
        if d in closes_by_day:
            return d, closes_by_day[d]
    return None


def needed_average(g, years):
    """The yearly growth the model's own EPS path averages over `years` years (1 or 2) when its first-year growth is g."""
    return g if years == 1 else ((1 + g) * (1 + EPS_GROWTH_FADE * g)) ** 0.5 - 1


def lookback_verdict(got, need):
    """'ahead', 'close' or 'behind': the yearly growth that came against the yearly growth the price needed."""
    diff = got - need
    return "ahead" if diff >= LB_VERDICT_PP else "behind" if diff <= -LB_VERDICT_PP else "close"


def _month_year(day):
    """'2023-12-31' -> 'Dec 2023'."""
    return datetime.fromisoformat(day).strftime("%b %Y")


def lookback_actual(by_day, day, price, e0, e):
    """What the price really did by a later year-end `day`, for the lines that set it beside the EPS: "price_at" (the close then; None when
    Yahoo has none near that year-end) and "price_chg", and, when that year's EPS `e` is known and positive, "eps_chg" (against the EPS `e0`
    at the price `price`), "pe_at" (the close over that year's EPS) and "pe_chg". The price change is the EPS change times the P/E change."""
    out = {"price_at": None, "price_chg": None, "eps_chg": None, "pe_at": None, "pe_chg": None}
    got = price_on(by_day, day)
    if got is None or not price > 0 or not got[1] > 0:
        return out
    px = got[1]
    out["price_at"], out["price_chg"] = px, px / price - 1
    if e is not None and e > 0:
        out.update(eps_chg=e / e0 - 1, pe_at=px / e, pe_chg=(px / e) / (price / e0) - 1)
    return out


def _lookback_row(m, cfg, d, eps, days, by_day):
    """One year-end of the look-back: the price and EPS then, the P/E on the EPS one and two years later, what the price needed and what came,
    and what the price really did by those later year-ends."""
    row = {"day": d, "label": f"Year to {_month_year(d)}", "skip": "", "later": []}
    here = eps[d]
    if here["eps"] is None:
        row["skip"] = here["why"]
        return row
    if here["eps"] <= 0:
        row["skip"] = "EPS was zero or negative that year, so there is no P/E to look back on."
        return row
    got = price_on(by_day, d)
    if got is None:
        row["skip"] = "Yahoo's price history does not reach back to that year-end."
        return row
    price_day, price = got
    e0 = here["eps"]
    pe = price / e0
    row.update(price_day=price_day, price=price, eps=e0, pe=pe, how=here["how"])
    d1 = next_year(days, d)
    d2 = next_year(days, d1) if d1 else None
    for years, dn in ((1, d1), (2, d2)):
        if dn is None:
            continue
        cell = eps[dn]
        e = cell["eps"]
        row["later"].append({"years": years, "day": dn, "eps": e, "pe": price / e if (e is not None and e > 0) else None,
                             "how": cell["how"], **lookback_actual(by_day, dn, price, e0, e)})
    usable = [x for x in row["later"] if x["eps"] is not None]
    if usable:
        far = usable[-1]                               # the farthest later year that has a figure
        n = far["years"]
        need = priced_in_growth({"eps_ttm": e0, "price": price, "pe_ttm": pe}, cfg)
        g_need = need["g"] if need["status"] == "found" else 0.0 if need["status"] == "covered" else PRICED_G_MAX
        need_avg = needed_average(g_need, n)
        if far["eps"] > 0:
            grew = (far["eps"] / e0) ** (1.0 / n) - 1
            verdict = lookback_verdict(grew, need_avg)
        else:
            grew, verdict = None, "behind"             # the earnings turned into a loss
        row.update(need={"status": need["status"], "avg": need_avg, "years": n}, got={"years": n, "g": grew}, verdict=verdict)
    return row


def lookback_rows(m, cfg, src, closes, splits):
    """The look-back rows, oldest year-end first: every year-end with a following year of EPS, the latest LB_MAX_ROWS of them."""
    eps = lookback_eps(src, splits)
    days = sorted(eps)
    by_day = dict(closes)
    anchors = [d for d in days if next_year(days, d)]
    return [_lookback_row(m, cfg, d, eps, days, by_day) for d in anchors[-LB_MAX_ROWS:]]


def lookback_split_notes(rows, splits):
    """One sentence when a stock split came after any year that was used, saying how the older EPS was put on today's share count."""
    hows = set()
    for r in rows:
        hows.add(r.get("how"))
        hows.update(x.get("how") for x in r.get("later", []))
    if not hows & {"adjusted", "reported"}:
        return []
    first = min(r["day"] for r in rows)
    seen = ", ".join(f"{split_text(ratio)} on {day}" for day, ratio in splits if day > first)
    head = f"A stock split came after some of these years ({seen}). "
    if "reported" in hows:
        return [head + "Yahoo's older EPS for some years was per the shares of that day, so the app divided it by the split to bring it in line "
                       "with the split-adjusted prices."]
    return [head + "Yahoo's older EPS already allowed for it, which the app checked against today's share count, so the prices and the EPS "
                   "are on one footing."]


def collect_lookback(m, cfg, src, get_hist=None):
    """Everything the look-back panel shows -> {"status", "rows", "counts", "notes", "error"}. status is 'ok'; 'mismatch' (price and
    statements in different currencies, so a P/E would mix them); 'few' (no year-end has a following year of EPS); or 'no_history' (Yahoo
    sent no usable price history, and "error" names what went wrong). get_hist(symbol) is the fetch, replaceable for testing."""
    out = {"status": "ok", "rows": [], "counts": {"ahead": 0, "close": 0, "behind": 0}, "notes": [], "error": ""}
    if m.get("currency_mismatch"):
        out["status"] = "mismatch"
        return out
    days = sorted((src or {}).get("eps") or {})
    if not [d for d in days if next_year(days, d)]:
        out["status"] = "few"
        return out
    try:
        hist = (get_hist or fetch_lookback_history)(m["ticker"])
        closes, splits = hist["closes"], hist["splits"]
    except Exception as exc:  # noqa: BLE001 - the price history is an extra: any failure just means no look-back this time
        out.update(status="no_history", error=type(exc).__name__)
        return out
    out["rows"] = lookback_rows(m, cfg, src, closes, splits)
    for r in out["rows"]:
        if r.get("verdict"):
            out["counts"][r["verdict"]] += 1
    out["notes"] = lookback_split_notes(out["rows"], splits)
    return out


def _signed_price(v, sym):
    """A price with the minus sign in front of the currency symbol."""
    return ("-" if v < 0 else "") + fmt_price(abs(v), sym)


def lookback_verdict_line(r):
    """The sentence that sets what the price needed against what came, for a row that has a verdict."""
    need, got = r["need"], r["got"]
    unit = " a year" if need["years"] == 2 else ""
    ask = ("no growth" if need["status"] == "covered" else
           f"more than {need['avg'] * 100:.0f}%{unit}" if need["status"] == "above" else f"about {need['avg'] * 100:.0f}%{unit}")
    span = "in the next year" if need["years"] == 1 else "over the next two years"
    if got["g"] is None:
        came = "EPS fell to a loss instead"
    else:
        came = (f"EPS {'grew' if got['g'] >= 0 else 'fell'} {abs(got['g']) * 100:.0f}%{unit}: "
                + {"ahead": "faster than needed", "close": "about as fast as needed", "behind": "slower than needed"}[r["verdict"]])
    return f"The price needed {ask} {span}. {came}."


def _signed_pct(v):
    """A change as a whole-number percentage with its sign: '+33%', '-20%', '0%'."""
    n = round(v * 100)
    return "0%" if n == 0 else f"{n:+,d}%"


def lookback_price_line(r, x, sym):
    """One line of what the price really did by a later year-end, beside the EPS: the close then and its change, the EPS change and the P/E
    change (the price change is the EPS change times the P/E change) with the P/E then and now. It says why when the EPS or the close is
    missing."""
    when = "Price a year on" if x["years"] == 1 else "Price two years on"
    if x.get("price_at") is None:
        return f"{when}: n/a (Yahoo's price history has no close near that year-end)"
    head = f"{when}: {fmt_price(x['price_at'], sym)} ({_signed_pct(x['price_chg'])})"
    if x["eps"] is None:
        return f"{head}; EPS n/a (a stock split makes the older EPS unreliable)"
    if x.get("eps_chg") is None:
        return f"{head}; EPS was a loss, so no P/E change"
    return f"{head}; EPS {_signed_pct(x['eps_chg'])}, P/E {_signed_pct(x['pe_chg'])} ({r['pe']:.1f}x → {x['pe_at']:.1f}x)"


def lookback_has_price_lines(rows):
    """Whether any row has a close at a later year-end, so the note that explains the price lines is worth showing."""
    return any(x.get("price_at") is not None for r in rows for x in r.get("later", []))


def lookback_tiles(rows, sym):
    """The rows as tiles for rng_tiles_html: a label, a value (the P/E then and the P/E on the latest later EPS) and some small lines: the
    P/E then, the P/E of the same price on each later EPS, the verdict, and what the price really did by each later year-end."""
    tiles = []
    for r in rows:
        if r["skip"]:
            tiles.append((r["label"], "can't check", [r["skip"]]))
            continue
        later_pe = [x["pe"] for x in r["later"] if x["pe"] is not None]
        value = f"{r['pe']:.0f}x → {later_pe[-1]:.0f}x" if later_pe else f"{r['pe']:.0f}x"
        lines = [f"Then: {fmt_price(r['price'], sym)} on EPS {fmt_price(r['eps'], sym)} = {r['pe']:.1f}x"]
        for x in r["later"]:
            when = "A year on" if x["years"] == 1 else "Two years on"
            if x["eps"] is None:
                lines.append(f"{when}: n/a (a stock split makes the older EPS unreliable)")
            elif x["pe"] is None:
                lines.append(f"{when}: EPS {_signed_price(x['eps'], sym)}, a loss, so no P/E")
            else:
                lines.append(f"{when}: EPS {fmt_price(x['eps'], sym)} = {x['pe']:.1f}x")
        if r.get("verdict"):
            lines.append(lookback_verdict_line(r))
        lines += [lookback_price_line(r, x, sym) for x in r["later"]]
        tiles.append((r["label"], value, lines))
    return tiles


def lookback_counts_line(counts):
    """How many of the checked year-ends came out ahead of, close to and behind what the price needed. Empty when none was checked."""
    n = sum(counts.values())
    if n == 0:
        return ""
    return (f"Of the {n} year-end{'' if n == 1 else 's'} checked, EPS grew faster than the price needed in {counts['ahead']}, "
            f"about as fast in {counts['close']} and slower in {counts['behind']}.")


def _years_word(n):
    """'1 year', '4 years'."""
    return f"{n} year{'' if n == 1 else 's'}"


def lookback_gap_text(facts):
    """The sentence for a company with nothing to look back on: what Yahoo's yearly statements lacked, from lookback_facts (or, when reading
    them failed, the name of the error). It never claims more than the facts say."""
    if not isinstance(facts, dict) or not facts:
        return "The look-back could not read this company's yearly figures, so there is nothing to look back on."
    if facts.get("error"):
        return (f"The look-back could not read this company's yearly figures ({facts['error']}), so there is nothing to look back on. "
                "The numbers above are unaffected.")
    if not facts.get("years"):
        return f"Yahoo's yearly statements did not arrive for this company, so there is nothing to look back on. {LB_RETRY}"
    first, last = facts.get("first"), facts.get("last")
    span = (f", {_month_year(first)}" if first == last else f", {_month_year(first)} to {_month_year(last)}") if first and last else ""
    head = f"Yahoo's yearly statements for this company ({_years_word(facts['years'])}{span}) had no earnings per share"
    if max(facts.get("ni") or 0, facts.get("cf_ni") or 0) < LB_MIN_YEARS:
        return f"{head}, and not enough net income to work it out from, so there is nothing to look back on. {LB_RETRY}"
    if not facts.get("shares"):
        return f"{head}, and no share count to work it out from net income, so there is nothing to look back on. {LB_RETRY}"
    if facts.get("fits") is False:
        return (f"{head}, and the share count Yahoo gave does not fit its own earnings per share (a second share class, perhaps), so net "
                "income could not be turned into EPS with confidence. There is nothing to look back on.")
    return f"{head}, and net income could not be turned into EPS, so there is nothing to look back on. {LB_RETRY}"


def lookback_gap_detail(facts):
    """One line of what arrived, under that sentence, so a screenshot says what Yahoo sent. Empty when no statement arrived at all."""
    if not isinstance(facts, dict) or not facts.get("years"):
        return ""
    share = "missing" if not facts.get("shares") else "does not fit Yahoo's trailing EPS" if facts.get("fits") is False else "found"
    return (f"What arrived: EPS for {_years_word(facts.get('eps') or 0)}, net income for {_years_word(facts.get('ni') or 0)} "
            f"(cash-flow statement: {_years_word(facts.get('cf_ni') or 0)}), share count {share}.")


def lookback_strip_html(rows, sym):
    """The tiles as one strip inside the look-back's own wrapper (sa-lb): on a phone the style sheet lets every line of a card run the
    card's full width, which the pinned strip (one short line a card) does not need."""
    return f'<div class="sa-lb">{rng_tiles_html(lookback_tiles(rows, sym))}</div>'


# ══════════════════════════════════════════════════════════════════════════════
# 6. VENTURE LENS
# ══════════════════════════════════════════════════════════════════════════════
def venture_inputs_from_snapshot(snap, nrr=None, tam=None):
    """Public growth company -> venture inputs. Values are in millions. NRR and TAM are never guessed."""
    info, inc, cf = snap["info"], snap["income"], snap["cashflow"]
    t = snap["ticker"]
    sym = currency_symbol(info.get("financialCurrency") or info.get("currency"), t)
    rev_pts = stmt_series(inc, "Total Revenue", "Operating Revenue")
    rev = coalesce(first_num(info, "totalRevenue"), rev_pts[-1][1] if rev_pts else None)
    growth, growth_src = first_num(info, "revenueGrowth"), "Latest-quarter YoY from Yahoo (not ARR)"
    if growth is None and len(rev_pts) >= 2 and rev_pts[-2][1] > 0:
        growth, growth_src = rev_pts[-1][1] / rev_pts[-2][1] - 1, "Last two annual filings"
    gm_pts = margin_series(stmt_series(inc, "Gross Profit"), rev_pts)
    gm = coalesce(nz(first_num(info, "grossMargins")), gm_pts[-1][1] if gm_pts else None)
    fcf_pts = fcf_series(cf)
    fcf = coalesce(first_num(info, "freeCashflow"), fcf_pts[-1][1] if fcf_pts else None)
    cash, debt = first_num(info, "totalCash"), first_num(info, "totalDebt")
    mm = lambda v: v / 1e6 if v is not None else None
    return {
        "name": info.get("longName") or info.get("shortName") or t,
        "ticker": t, "sym": sym, "source": "ticker", "fetched_at": snap["fetched_at"],
        "revenue": mm(rev), "growth": growth, "growth_src": growth_src, "gross_margin": gm,
        "nrr": nrr, "tam": tam,
        "cash": mm(cash), "debt": mm(debt),
        "burn": mm(-fcf) if fcf is not None else None,  # positive = burning cash
    }


def venture_derive(vi):
    """Burn multiple, runway and Rule of 40 from raw inputs, so the inputs can never contradict each other."""
    rev, g, burn, cash = vi["revenue"], vi["growth"], vi["burn"], vi["cash"]
    net_new = rev * g / (1 + g) if (rev and g is not None and g > -1) else None
    if burn is None:
        bm = None
    elif burn <= 0:
        bm = 0.0                       # self-funding
    elif net_new is None:
        bm = None
    elif net_new <= 0:
        bm = math.inf                  # burning cash without adding revenue
    else:
        bm = burn / net_new
    if burn is not None and burn <= 0:
        runway = math.inf              # self-funding
    elif burn is None or cash is None:
        runway = None
    else:
        runway = cash / (burn / 12)
    rule40 = (g - burn / rev) * 100 if (rev and g is not None and burn is not None) else None
    return {
        "net_new": net_new, "burn_multiple": bm, "runway": runway, "rule40": rule40,
        "burning": burn is not None and burn > 0,
    }


def build_venture_pillars(vi, d):
    out = []

    def add(ref, group, name, weight, value, fmt, cuts, higher, note):
        out.append(Pillar(ref, group, name, weight, value, fmt(value) if value is not None else "n/a",
                          tier(value, cuts, higher), note))

    def fmt_bm(v):
        return "Self-funding" if v == 0 else ("No net new revenue" if math.isinf(v) else f"{v:.2f}x")

    def fmt_runway(v):
        return "Self-funding" if math.isinf(v) else f"{v:.0f} months"

    add("V1", "Unit economics", "Gross margin", 15, vi["gross_margin"], lambda v: f"{v * 100:.1f}%",
        (0.75, 0.60, 0.45, 0.30), True, "Room to fund R&D and sales as the company scales.")
    add("V2", "Growth", "Revenue / ARR growth (YoY)", 20, vi["growth"], lambda v: f"{v * 100:.0f}%",
        (1.0, 0.5, 0.25, 0.10), True, vi.get("growth_src") or "")
    add("V3", "Efficiency", "Burn multiple", 20, d["burn_multiple"], fmt_bm, (1.0, 1.5, 2.0, 3.0), False,
        "Net burn / net new revenue. At or under 1x is excellent, over 3x is poor.")
    add("V4", "Retention", "Net revenue retention", 15, vi["nrr"], lambda v: f"{v * 100:.0f}%",
        (1.20, 1.10, 1.00, 0.90), True, "Not available from Yahoo. Enter it yourself if you know it.")
    tam_score = TAM_SCORES.get(vi["tam"])
    out.append(Pillar("V5", "Market", "Addressable market (TAM)", 10,
                      float(tam_score) if tam_score else None, vi["tam"] or "n/a", tam_score,
                      "Your own judgement; leave it unknown rather than guess."))
    add("V6", "Risk", "Cash runway", 20, d["runway"], fmt_runway, (24, 18, 12, 6), True,
        "Cash / monthly net burn. Ignores debt maturities and any planned raise.")
    return out


def venture_gates(vi, d):
    hard, soft, flags = [], [], []
    rw, bm = d["runway"], d["burn_multiple"]
    if rw is not None and rw < 12:
        hard.append(("Runway under 12 months", f"About {rw:.0f} months of cash at the current burn."))
    elif rw is not None and rw < 18:
        soft.append(("Runway under 18 months", f"About {rw:.0f} months of cash at the current burn."))
    if bm is not None and bm > 3:
        hard.append(("Burn multiple above 3x", "Cash is being converted into new revenue very inefficiently."))
    if vi["nrr"] is not None and vi["nrr"] < 1.0:
        soft.append(("Net revenue retention below 100%", "The existing customer base is shrinking."))
    if vi.get("debt") and vi["cash"] is not None and d["burning"] and vi["debt"] > vi["cash"]:
        soft.append(("Debt exceeds cash while burning", "Refinancing risk: debt is larger than the cash buffer."))

    if vi["gross_margin"] is not None and vi["gross_margin"] < 0.40:
        flags.append(("Low gross margin", f"At {vi['gross_margin'] * 100:.0f}% there is little room to fund opex as it scales."))
    if vi["growth"] is not None and vi["growth"] < 0.25 and d["burning"]:
        flags.append(("Burning cash at low growth", f"Growth of {vi['growth'] * 100:.0f}% may not justify the burn."))
    if vi["growth"] is not None and vi["growth"] > PROJECTION_GROWTH_CAP:
        flags.append(("Growth capped in the projection",
                      f"Only {PROJECTION_GROWTH_CAP:.0%} is used as starting growth; extreme rates do not persist."))
    if vi["source"] == "ticker":
        flags.append(("Burn is a free-cash-flow proxy",
                      "It includes capex, which can overstate operating burn for capital-intensive companies, "
                      "and excludes stock-based compensation."))
    return hard, soft, flags


def project_venture(vi, fade, cost_ratio):
    """Simple operating model -> (DataFrame by year, summary). All amounts in millions.

    Revenue grows at start_growth x fade^t. Gross profit = revenue x gross margin. The cash cost base
    (everything below gross profit, derived from today's burn) grows at cost_ratio x revenue growth,
    which is the operating leverage assumption. Net burn = cost base - gross profit.
    """
    rev0, gm, burn0, cash0 = vi["revenue"], vi["gross_margin"], vi["burn"], vi["cash"]
    g0 = min(vi["growth"], PROJECTION_GROWTH_CAP)
    gp = rev0 * gm
    cost = max(gp + burn0, 0.0)
    cash = cash0 if cash0 is not None else float("nan")
    rows = [{"Year": 0, "Revenue": rev0, "Gross profit": gp, "Cash costs": cost, "Net burn": burn0, "Cash": cash}]
    rev = rev0
    for t in range(1, PROJECTION_YEARS + 1):
        g_t = g0 * fade ** t
        rev *= 1 + g_t
        gp = rev * gm
        cost *= 1 + g_t * cost_ratio
        burn = cost - gp
        cash -= burn
        rows.append({"Year": t, "Revenue": rev, "Gross profit": gp, "Cash costs": cost, "Net burn": burn, "Cash": cash})
    df = pd.DataFrame(rows)

    burns = df["Net burn"].tolist()
    be_months, be_idx = None, None
    if burns[0] <= 0:
        be_months, be_idx = 0.0, 0
    else:
        for i in range(1, len(burns)):
            if burns[i] <= 0:
                frac = burns[i - 1] / (burns[i - 1] - burns[i])
                be_months, be_idx = ((i - 1) + frac) * 12, i
                break
    upto = burns[1:(be_idx + 1)] if be_idx is not None else burns[1:]
    cum_burn = sum(b for b in upto if b > 0)
    min_cash = df["Cash"].min()
    gap = None if (cash0 is None or math.isnan(min_cash)) else max(0.0, -min_cash)
    return df, {"breakeven_months": be_months, "cum_burn": cum_burn, "funding_gap": gap}


def breakeven_message(summary):
    be = summary["breakeven_months"]
    if be is None:
        return "warning", (f"Not projected to reach cash breakeven within {PROJECTION_YEARS} years at these "
                           "assumptions. Growth would have to hold up, or costs grow more slowly than assumed.")
    if be == 0:
        return "success", "Already at or above cash breakeven (net burn is zero or negative)."
    years = be / 12
    if be <= 24:
        return "success", f"Near-term breakeven: about {be:.0f} months ({years:.1f} years) in this illustrative model."
    if be <= 48:
        return "info", f"Medium-term breakeven: about {years:.1f} years in this illustrative model. Watch the cash buffer."
    return "warning", f"Extended horizon: breakeven is about {years:.1f} years out. The funding line below shows whether cash lasts that long."


def funding_message(summary, cash, sym):
    gap, cum = summary["funding_gap"], summary["cum_burn"]
    if gap is None:
        return "info", (f"Cumulative burn before breakeven is about {fmt_mm(cum, sym)}. Cash on hand is unknown, "
                        "so the funding gap cannot be computed.")
    if gap > 0:
        return "warning", (f"Projected funding gap of about {fmt_mm(gap, sym)}: cash runs out before breakeven, "
                           "which implies new equity (dilution) or debt.")
    return "success", f"Cash on hand ({fmt_mm(cash, sym)}) covers the projected burn of about {fmt_mm(cum, sym)} through breakeven."


# ══════════════════════════════════════════════════════════════════════════════
# 6b. LOOK AND FEEL  (version 2.4: designed for a phone screen first)
# ══════════════════════════════════════════════════════════════════════════════
# The blocks below are plain HTML shown with st.markdown(..., unsafe_allow_html=True). Rules that keep them safe:
#   * every piece of text that did not come from this file goes through h(), which escapes markup, collapses white
#     space and writes "$" as a character code (Streamlit would otherwise read $...$ as LaTeX);
#   * each block is one line with no blank lines and no leading spaces, because markdown ends an HTML block at a blank
#     line and turns a line indented by four spaces into code;
#   * colours are tints of one hue over the page background, and text inherits the page colour, so a block reads the
#     same on a light page and on a dark one. The phone's dark mode does not decide that: this app's .streamlit/config.toml sets
#     theme options without a base, so the page is light on a phone in dark mode. The one block that needs an opaque background
#     of its own, the pinned strip, therefore gets its background and its text colour together, from strip_css().
# The CSS at the end of STYLE that touches Streamlit's own widgets is cosmetic only: if a selector stops matching in a
# future Streamlit version the widget simply keeps its default look.
STYLE = """
:root{--sa-line:rgba(127,127,127,.32);--sa-fill:rgba(127,127,127,.08);--sa-track:rgba(127,127,127,.24)}
.sa-strong{--c:#2f9e63;--bg:rgba(47,158,99,.16)}
.sa-mixed{--c:#d99a06;--bg:rgba(217,154,6,.18)}
.sa-weak{--c:#d64545;--bg:rgba(214,69,69,.16)}
.sa-insufficient{--c:#8a94a3;--bg:rgba(138,148,163,.18)}
.sa-brand{display:flex;align-items:center;gap:.7rem;margin:.1rem 0 .9rem}
.sa-logo{flex:none;width:2.4rem;height:2.4rem;border-radius:.7rem;background:linear-gradient(135deg,#0f766e,#14a392);display:flex;align-items:center;justify-content:center}
.sa-logo:after{content:"✓";color:#fff;font-weight:800;font-size:1.3rem;line-height:1}
.sa-app{font-size:1.2rem;font-weight:700;line-height:1.15}
.sa-sub{font-size:.8rem;opacity:.65;margin-top:.12rem}
.sa-card{border:1px solid var(--sa-line);border-radius:16px;padding:16px;background:var(--sa-fill);margin:.3rem 0 .8rem}
.sa-name{font-size:1.3rem;font-weight:700;line-height:1.2;overflow-wrap:anywhere}
.sa-meta{font-size:.84rem;opacity:.68;margin-top:.2rem;overflow-wrap:anywhere}
.sa-price{font-size:1.55rem;font-weight:700;line-height:1;margin-top:.85rem}
.sa-price small{font-size:.82rem;font-weight:400;opacity:.68;margin-left:.55rem}
.sa-h{font-size:.72rem;letter-spacing:.06em;text-transform:uppercase;opacity:.6;margin:.9rem 0 .35rem}
.sa-kick{font-size:.72rem;letter-spacing:.06em;text-transform:uppercase;opacity:.6;margin-top:1.05rem}
.sa-verdict{display:flex;align-items:center;justify-content:space-between;gap:.75rem;margin-top:.4rem}
.sa-pill{display:inline-flex;align-items:center;gap:.5rem;padding:.42rem .95rem;border-radius:999px;font-weight:700;font-size:1.02rem;border:1.5px solid var(--c);background:var(--bg)}
.sa-pill:before{content:"";width:.6rem;height:.6rem;border-radius:50%;background:var(--c)}
.sa-score{font-size:1.55rem;font-weight:700;line-height:1;white-space:nowrap}
.sa-score small{font-size:.85rem;font-weight:400;opacity:.65}
.sa-gauge{position:relative;height:10px;border-radius:999px;margin:1.05rem 0 2.1rem}
.sa-mark{position:absolute;top:50%;width:20px;height:20px;margin:-10px 0 0 -10px;border-radius:50%;background:#fff;border:4px solid var(--c);box-shadow:0 1px 4px rgba(0,0,0,.4)}
.sa-tick{position:absolute;top:20px;font-size:.68rem;opacity:.62;transform:translateX(-50%);white-space:nowrap}
.sa-reason{font-size:.88rem;line-height:1.4;overflow-wrap:anywhere}
.sa-foot{font-size:.74rem;opacity:.55;margin-top:.75rem}
.sa-tiles{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:8px;margin:.4rem 0 .8rem}
.sa-tiles .sa-tile:last-child:nth-child(odd){grid-column:1/-1}
@media (min-width:640px){.sa-tiles.sa-four{grid-template-columns:repeat(4,minmax(0,1fr))}.sa-tiles.sa-four .sa-tile:last-child:nth-child(odd){grid-column:auto}}
.sa-tile{border:1px solid var(--sa-line);border-radius:12px;padding:10px 12px;background:var(--sa-fill);display:flex;flex-direction:column}
.sa-tl{font-size:.8rem;opacity:.74;overflow-wrap:anywhere}
.sa-tv{font-size:1.3rem;font-weight:700;margin-top:.12rem;overflow-wrap:anywhere}
.sa-ts{font-size:.82rem;opacity:.74;margin-top:.12rem;line-height:1.3;overflow-wrap:anywhere}
.sa-mini{height:5px;border-radius:99px;background:var(--sa-track);margin-top:auto;overflow:hidden}
.sa-tile .sa-tv,.sa-tile .sa-ts{margin-bottom:.1rem}
.sa-hasbar .sa-tv{margin-bottom:.55rem}
.sa-mini span{display:block;height:100%;background:var(--c)}
.sa-group{display:flex;justify-content:space-between;align-items:baseline;gap:.5rem;margin:1.1rem 0 .4rem;font-weight:700}
.sa-group small{font-weight:600;opacity:.7;white-space:nowrap}
.sa-row{border:1px solid var(--sa-line);border-radius:12px;padding:10px 12px;margin:0 0 6px;background:var(--sa-fill)}
.sa-row summary{list-style:none;cursor:pointer;display:block}
.sa-row summary::-webkit-details-marker{display:none}
.sa-chev{flex:none;margin-left:.15rem;opacity:.5;font-size:1.1rem;line-height:1.6;transition:transform .15s}
.sa-row[open] .sa-chev{transform:rotate(90deg)}
.sa-note{font-size:.84rem;line-height:1.4;opacity:.85;margin-top:.55rem;padding-top:.55rem;border-top:1px solid var(--sa-line)}
.sa-rt{display:flex;gap:.6rem;align-items:flex-start}
.sa-rt>div{flex:1 1 auto;min-width:0}
.sa-ref{opacity:.5;margin-right:.4rem;font-weight:500;font-size:.85rem}
.sa-pn{font-weight:600;font-size:.95rem}
.sa-pm{font-size:.84rem;opacity:.74;margin-top:.12rem;overflow-wrap:anywhere}
.sa-sc{flex:none;min-width:2.2rem;text-align:center;font-weight:700;border-radius:8px;padding:.18rem .45rem;border:1.5px solid var(--c);background:var(--bg)}
.sa-bar{height:5px;border-radius:99px;background:var(--sa-track);margin-top:.55rem;overflow:hidden}
.sa-bar span{display:block;height:100%;background:var(--c)}
.sa-empty{border:1px dashed var(--sa-line);border-radius:16px;padding:22px 16px;text-align:center;margin:.8rem 0}
.sa-empty b{display:block;font-size:1.05rem;margin-bottom:.35rem}
.sa-empty span{opacity:.7;font-size:.9rem;line-height:1.45}
#MainMenu,footer,[data-testid="stDecoration"],[data-testid="stAppDeployButton"],.stDeployButton{display:none!important}
.block-container,[data-testid="stMainBlockContainer"]{padding-top:1.4rem!important;padding-bottom:4rem!important}
@media (max-width:640px){.block-container,[data-testid="stMainBlockContainer"]{padding-left:.9rem!important;padding-right:.9rem!important}}
.stButton>button,.stDownloadButton>button,[data-testid="stFormSubmitButton"]>button{width:100%;min-height:3rem;border-radius:12px;font-weight:600}
[data-testid="stElementContainer"]:has(.stButton),[data-testid="stElementContainer"]:has(.stDownloadButton),[data-testid="stElementContainer"]:has([data-testid="stFormSubmitButton"]),[data-testid="stElementContainer"]:has([data-testid="stButtonGroup"]){width:100%!important}
[data-testid="stButtonGroup"]{width:100%}
[data-testid="stButtonGroup"] button{flex:1 1 auto;min-width:max-content;min-height:2.75rem;justify-content:center}
.sa-end{height:4.5rem}
[class*="st-key-lookup_pick_"] button{justify-content:flex-start;text-align:left;white-space:normal;height:auto;padding:.75rem 1rem}
[data-testid="stForm"]{border:0!important;padding:0!important}
[data-testid="stMetric"]{border:1px solid var(--sa-line);border-radius:12px;padding:10px 12px;background:var(--sa-fill)}
[data-baseweb="tab"]{min-height:2.75rem}
[data-testid="stExpander"] summary{min-height:3rem}
[data-testid="stExpander"]{border-radius:12px}
input,textarea,select{font-size:16px!important}
html{-webkit-text-size-adjust:100%}
button,summary,[role="tab"]{touch-action:manipulation;-webkit-tap-highlight-color:transparent}
.sa-tiles.sa-three{grid-template-columns:repeat(3,minmax(0,1fr));gap:6px;margin:0 0 .4rem}
.sa-tiles.sa-three .sa-tile:last-child:nth-child(odd){grid-column:auto}
.sa-live .sa-tiles.sa-three{grid-template-columns:minmax(0,1fr) minmax(0,1fr) minmax(0,1.2fr)}
.sa-live .sa-tile{padding:8px 8px}
.sa-live .sa-tl{font-size:clamp(.74rem,3.3vw,.86rem);font-weight:600;opacity:.8}
.sa-live .sa-tv{font-size:clamp(1rem,5.2vw,1.45rem);line-height:1.25}
.sa-live .sa-tv small{font-size:.72rem;font-weight:500;opacity:.75;margin-left:.12rem}
.sa-live .sa-tile.sa-long .sa-tv{font-size:clamp(.9rem,4.4vw,1.25rem)}
.sa-live .sa-tile.sa-xlong .sa-tv{font-size:clamp(.8rem,3.6vw,1.05rem)}
.sa-live .sa-ts{font-size:clamp(.74rem,3.3vw,.86rem);opacity:.8}
.sa-lst{font-size:clamp(.86rem,3.6vw,.95rem);line-height:1.35;text-wrap:balance}
.sa-lst2{font-size:clamp(.8rem,3.3vw,.88rem);line-height:1.35;opacity:.85;margin-top:.1rem;text-wrap:balance}
.sa-chip{display:inline-block;max-width:100%;font-size:.84rem;line-height:1.3;padding:.2rem .65rem;border-radius:14px;border:1px solid var(--sa-line);background:var(--sa-fill);opacity:.9;margin:-.45rem 0 0;overflow-wrap:anywhere}
.sa-chip.sa-on{border-color:#14a392;background:rgba(20,163,146,.14);opacity:1}
[data-testid="stElementContainer"]:has(.sa-live){position:sticky;top:3.4rem;z-index:60;padding:6px 0 4px;border-bottom:1px solid var(--sa-line)}
@media (max-width:640px){[data-testid="stHorizontalBlock"]:has([data-testid="stMetric"]){flex-wrap:wrap!important;gap:.5rem!important}[data-testid="stHorizontalBlock"]:has([data-testid="stMetric"])>[data-testid="stColumn"],[data-testid="stHorizontalBlock"]:has([data-testid="stMetric"])>[data-testid="column"]{min-width:calc(50% - .5rem)!important;flex:1 1 calc(50% - .5rem)!important}}
.sa-rng .sa-tile{padding:10px 12px}
.sa-rng .sa-tl{font-size:.88rem;font-weight:600;opacity:.8}
.sa-rng .sa-tv{font-size:1.4rem;line-height:1.25}
.sa-rng .sa-tile.sa-long .sa-tv{font-size:1.3rem}
.sa-rng .sa-tile.sa-xlong .sa-tv{font-size:1.15rem}
.sa-rng .sa-ts{font-size:.86rem;opacity:.8}
@media (max-width:640px){.sa-rng .sa-tiles.sa-three{grid-template-columns:minmax(0,1fr);gap:8px}.sa-rng .sa-tile{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);column-gap:12px;row-gap:2px;align-items:baseline}.sa-rng .sa-tl{grid-column:1;grid-row:1}.sa-rng .sa-tv{grid-column:2;grid-row:1;text-align:right;margin:0}.sa-rng .sa-ts{margin:0}}
@media (max-width:640px){.sa-lb .sa-rng .sa-ts{grid-column:1/-1}}
"""

RESULT_KINDS = ("strong", "mixed", "weak", "insufficient")
PLOT_CONFIG = {"displayModeBar": False, "scrollZoom": False}   # no toolbar, and a swipe over a chart still scrolls the page


def h(text):
    """Text made safe for the HTML blocks in this section: markup escaped, white space collapsed to single spaces, and
    dollar signs written as character codes so that Streamlit's markdown cannot read them as LaTeX."""
    return html_lib.escape(" ".join(str(text).split()), quote=True).replace("$", "&#36;")


def band(score):
    """The colour band of a score: the same cut-offs as the result (Strong from STRONG_MIN, Mixed from MIXED_MIN)."""
    if score is None:
        return "insufficient"
    return "strong" if score >= STRONG_MIN else "mixed" if score >= MIXED_MIN else "weak"


def show_html(block):
    st.markdown(block, unsafe_allow_html=True)


# The pinned strip must have a background of its own (what scrolls under it must not show through), and a text colour that suits that
# background. They are therefore always set together, on the strip and on the sticky box around it. Each pair is Streamlit's own
# page background and text colour for that theme. The page is drawn light unless Streamlit reports otherwise: this app's
# .streamlit/config.toml sets theme options without a base, which gives the light theme.
STRIP_COLORS = {"light": ("#ffffff", "#31333f"), "dark": ("#0e1117", "#fafafa")}      # theme -> (background, text)
FALLBACK_THEME = "light"


def host_theme():
    """'light' or 'dark': the theme the page is drawn in, as Streamlit reports it (st.context.theme.type, which only newer Streamlit
    versions have). An older Streamlit, a run before the browser has said, any other answer or any error gives FALLBACK_THEME."""
    try:
        kind = st.context.theme.type
    except Exception:  # noqa: BLE001 - an older Streamlit has no st.context.theme, and a newer one may not know the theme yet
        return FALLBACK_THEME
    return kind if isinstance(kind, str) and kind in STRIP_COLORS else FALLBACK_THEME


def strip_css(theme=None):
    """The rules that colour the pinned strip: the strip itself and the sticky box around it get the same background, and the strip
    gets the text colour that goes with it. Any theme but 'light' and 'dark' is read as FALLBACK_THEME."""
    pair = STRIP_COLORS.get(theme) if isinstance(theme, str) else None
    bg, fg = pair or STRIP_COLORS[FALLBACK_THEME]
    return (f".sa-live{{background:{bg};color:{fg}}}\n"
            f'[data-testid="stElementContainer"]:has(.sa-live){{background:{bg}}}')


def style_html(theme=None):
    """The page's style sheet as one <style> block: STYLE, then the strip's colours for this theme (later rules win)."""
    return f"<style>{STYLE}\n{strip_css(theme)}</style>"


def show_style():
    show_html(style_html(host_theme()))


def brand_html():
    return ('<div class="sa-brand"><div class="sa-logo"></div><div><div class="sa-app">Anti-Fragile Screener</div>'
            '<div class="sa-sub">Stock and startup screening · research only</div></div></div>')


IDLE_TEXT = {
    MODE_PUBLIC: ("Search a company to begin",
                  "Type a company name or a ticker symbol above, then tap Run audit. Try Apple, NVDA, Tata Motors or RELIANCE.NS."),
    MODE_VENTURE: ("Run the growth lens",
                   "Type a listed company or enter your own startup numbers above, then tap Run audit."),
    MODE_MACRO: ("Load the macro backdrop",
                 "Tap Load backdrop to read US and India rates, inflation and market signals side by side."),
}


def empty_html(mode=MODE_PUBLIC):
    """What the page says before anything has been run."""
    title, text = IDLE_TEXT.get(mode, IDLE_TEXT[MODE_PUBLIC])
    return f'<div class="sa-empty"><b>{h(title)}</b><span>{h(text)}</span></div>'


def gauge_html(score):
    """The score on a 0 to 5 scale, split into the Weak, Mixed and Strong bands with a marker at the score."""
    lo, hi = MIXED_MIN / 5 * 100, STRONG_MIN / 5 * 100
    red, amber, green = "rgba(214,69,69,.5)", "rgba(217,154,6,.5)", "rgba(47,158,99,.5)"
    zones = (f"linear-gradient(90deg,{red} 0%,{red} {lo:g}%,{amber} {lo:g}%,{amber} {hi:g}%,{green} {hi:g}%,{green} 100%)")
    mark = "" if score is None else f'<span class="sa-mark" style="left:{min(max(score / 5 * 100, 0), 100):.1f}%"></span>'
    return (f'<div class="sa-gauge" style="background:{zones}">{mark}'
            f'<span class="sa-tick" style="left:{lo / 2:g}%">Weak</span>'
            f'<span class="sa-tick" style="left:{(lo + hi) / 2:g}%">Mixed</span>'
            f'<span class="sa-tick" style="left:{(hi + 100) / 2:g}%">Strong</span></div>')


def head_html(name, meta="", price=None):
    """Who the page is about: the name, one line of facts, and the price with the market cap beside it."""
    out = f'<div class="sa-name">{h(name)}</div>'
    if meta:
        out += f'<div class="sa-meta">{h(meta)}</div>'
    if price:
        out += f'<div class="sa-price">{h(price[0])}' + (f"<small>{h(price[1])}</small>" if price[1] else "") + "</div>"
    return out


def hero_html(name, meta, price, kind, label, score, reason, foot=""):
    """The card a result opens on: who it is, the rating, the score on its gauge, and the reason in one line."""
    if kind not in RESULT_KINDS:
        raise ValueError(f"unknown result kind {kind!r}")
    shown = "" if score is None else f'<div class="sa-score">{score:.2f}<small> / 5</small></div>'
    verdict = f'<div class="sa-kick">Screen result</div><div class="sa-verdict"><span class="sa-pill">{h(label)}</span>{shown}</div>'
    gauge = gauge_html(score) if score is not None and kind != "insufficient" else '<div style="height:.7rem"></div>'
    tail = f'<div class="sa-foot">{h(foot)}</div>' if foot else ""
    return (f'<div class="sa-card sa-{kind}">{head_html(name, meta, price)}{verdict}{gauge}'
            f'<div class="sa-reason">{h(reason)}</div>{tail}</div>')


def tile_html(label, value, sub="", score=None):
    """One number tile. With a score (0 to 5) it also draws a thin bar in that score's colour."""
    bar = "" if score is None else f'<div class="sa-mini"><span style="width:{min(max(score / 5 * 100, 0), 100):.0f}%"></span></div>'
    klass = "" if score is None else f" sa-hasbar sa-{band(score)}"
    sub_html = f'<div class="sa-ts">{h(sub)}</div>' if sub else ""
    return f'<div class="sa-tile{klass}"><div class="sa-tl">{h(label)}</div><div class="sa-tv">{h(value)}</div>{sub_html}{bar}</div>'


def tiles_html(tiles, four=False):
    """A grid of tiles: two across on a phone. With four=True it is four across on a wide screen."""
    return f'<div class="sa-tiles{" sa-four" if four else ""}">{"".join(tiles)}</div>'


def group_tiles_html(groups):
    tiles = [tile_html(g, "n/a" if v is None else f"{v:.2f} / 5", "", v) for g, v in groups.items()]
    return '<div class="sa-h">Score by group</div>' + tiles_html(tiles, four=True)


def pillar_rows_html(pillars):
    """Every pillar as a compact row: name, the figure behind it, its score, and a bar. Tapping a row opens its caveat."""
    _, _, group_scores = summarize(pillars)
    out = ['<div class="sa-rows">']
    for g in dict.fromkeys(p.group for p in pillars):
        gs = group_scores.get(g)
        out.append(f'<div class="sa-group"><span>{h(g)}</span><small>{"n/a" if gs is None else f"{gs:.2f} / 5"}</small></div>')
        for p in (q for q in pillars if q.group == g):
            shown = "-" if p.score is None else str(p.score)
            width = 0 if p.score is None else p.score * 20
            head = (f'<div class="sa-rt"><div><span class="sa-ref">{h(p.ref)}</span><span class="sa-pn">{h(p.name)}</span>'
                    f'<div class="sa-pm">{h(p.display)} · weight {p.weight:.0f}%</div></div>'
                    f'<span class="sa-sc">{h(shown)}</span>' + ('<span class="sa-chev">&rsaquo;</span>' if p.note else "") +
                    f'</div><div class="sa-bar"><span style="width:{width}%"></span></div>')
            if p.note:
                out.append(f'<details class="sa-row sa-{band(p.score)}"><summary>{head}</summary><div class="sa-note">{h(p.note)}</div></details>')
            else:
                out.append(f'<div class="sa-row sa-{band(p.score)}">{head}</div>')
    out.append("</div>")
    return "".join(out)


def macro_rows_html(rows):
    """The macro readings as rows: indicator, reading, when and where from, and whether its caution rule is active.
    Tapping a row shows the rule."""
    out = ['<div class="sa-rows">']
    for r in rows:
        sig = r["signal"]
        kind = "insufficient" if sig is None else "weak" if sig else "strong"
        badge = "n/a" if sig is None else "Caution" if sig else "Clear"
        from_where = " · ".join(x for x in ("as of " + r["as_of"] if r["as_of"] else "", r["source"] or "") if x)
        line = h(r["disp"]) + (" · " + h(from_where) if from_where else "")
        head = (f'<div class="sa-rt"><div><span class="sa-pn">{h(r["label"])}</span><div class="sa-pm">{line}</div></div>'
                f'<span class="sa-sc">{badge}</span>' + ('<span class="sa-chev">&rsaquo;</span>' if r["rule"] else "") + "</div>")
        if r["rule"]:
            out.append(f'<details class="sa-row sa-{kind}"><summary>{head}</summary>'
                       f'<div class="sa-note">Caution when: {h(r["rule"])}</div></details>')
        else:
            out.append(f'<div class="sa-row sa-{kind}">{head}</div>')
    out.append("</div>")
    return "".join(out)


_ISO_DAY = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")


def rich(text):
    """h() plus two touches for this file's own readings: **marks** become <b>, and a date is kept on one line (on a narrow phone
    it would otherwise break at its hyphens). The text is escaped first, so nothing but these marks can ever produce a tag."""
    out = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", h(text))
    return _ISO_DAY.sub(r'<span style="white-space:nowrap">\1</span>', out)


def risk_rows_html(rows):
    """The nine checks as tap-open rows (the same rows as the pillar list), grouped as look closer, nothing unusual and cannot be
    checked. The pill carries the number that was tested; tapping a row says why it matters, where to look and what trips it."""
    out = ['<div class="sa-rows">']
    for state in RISK_STATE_ORDER:
        group = [r for r in rows if r["state"] == state]
        if not group:
            continue
        out.append(f'<div class="sa-group"><span>{h(RISK_GROUPS[state])}</span><small>{len(group)}</small></div>')
        for r in group:
            why, where, rule = RISK_TEXT[r["key"]]
            head = (f'<div class="sa-rt"><div><span class="sa-pn">{h(r["title"])}</span>'
                    f'<div class="sa-pm">{rich(r["reading"])}</div></div>'
                    f'<span class="sa-sc">{h(r["figure"])}</span><span class="sa-chev">&rsaquo;</span></div>')
            note = (f'<div><b>Why it matters.</b> {h(why)}</div>'
                    f'<div style="margin-top:.4rem"><b>Where to look.</b> {h(where)}</div>'
                    f'<div style="margin-top:.4rem"><b>Flagged when.</b> {h(rule)}</div>')
            out.append(f'<details class="sa-row sa-{RISK_KIND[state]}"><summary>{head}</summary>'
                       f'<div class="sa-note">{note}</div></details>')
    out.append("</div>")
    return "".join(out)


def style_chart(fig, height=300):
    """Phone-sized chart: short, tight margins, legend underneath, and nothing that grabs a finger (no drag, no zoom)."""
    fig.update_layout(height=height, margin=dict(l=8, r=8, t=48, b=8), dragmode=False, title_font_size=14,
                      legend=dict(orientation="h", y=-0.22, x=0))
    fig.update_xaxes(fixedrange=True)
    fig.update_yaxes(fixedrange=True)
    return fig


def show_chart(fig):
    st.plotly_chart(fig, config=PLOT_CONFIG)


# ══════════════════════════════════════════════════════════════════════════════
# 7. UI HELPERS
# ══════════════════════════════════════════════════════════════════════════════
def pillar_dataframe(pillars):
    return pd.DataFrame([
        {
            "Ref": p.ref,
            "Group": p.group,
            "Pillar": p.name,
            "Weight": f"{p.weight:.0f}%",
            "Metric": p.display,
            "Score": str(p.score) if p.score is not None else "-",
            "Why it matters / caveat": p.note,
        }
        for p in pillars
    ])


def show_findings(hard, soft, flags):
    """Safety gates, then red flags, one under the other (two columns do not fit a phone)."""
    st.markdown("#### Safety gates")
    if not (hard or soft):
        say("success", "No safety gate triggered by the available data.")
    for title, detail in hard:
        say("error", f"**{title}.** {detail} Hard gate: caps the result at Weak.")
    for title, detail in soft:
        say("warning", f"**{title}.** {detail} Soft gate: caps the result at Mixed.")
    st.markdown("#### Red flags")
    if not flags:
        say("success", "No red flag triggered by the available data.")
    for title, detail in flags:
        say("warning", f"**{title}.** {detail}")


def show_scorecard(pillars, filename, title):
    """The pillars as tappable rows. The full table and its CSV download sit in a folded panel underneath."""
    st.caption(f"{title}. Tap a row to see why it matters.")
    show_html(pillar_rows_html(pillars))
    missing = [f"{p.ref} {p.name}" for p in pillars if p.score is None]
    if missing:
        st.caption("Left out of the score because no usable data was found: " + ", ".join(missing) + ".")
    with st.expander("Table view and download"):
        df = pillar_dataframe(pillars)
        st.dataframe(df, hide_index=True)
        st.download_button("Download scorecard (CSV)", df.to_csv(index=False).encode("utf-8"),
                           file_name=filename, mime="text/csv")


def raw_inputs_table(m):
    s, fs = m["sym"], m["fin_sym"]
    items = [
        ("Price", fmt_price(m["price"], s)),
        ("Market cap", fmt_big(m["market_cap"], s)),
        ("Revenue (TTM)", fmt_big(m["rev_ttm"], fs)),
        ("Net income (TTM)", fmt_big(m["ni_ttm"], fs)),
        ("Free cash flow (TTM)", fmt_big(m["fcf_ttm"], fs)),
        ("Total debt", fmt_big(m["total_debt"], fs)),
        ("Cash and short-term investments", fmt_big(m["cash"], fs)),
        ("Book equity (latest annual)", fmt_big(m["equity"], fs)),
        ("EPS (latest annual, rebuilt)" if m.get("reduced") else "EPS (latest annual)" if m.get("eps_src") == "annual" else
         "Trailing EPS (worked out)" if m.get("eps_src") else "Trailing EPS", fmt_price(m["eps_ttm"], s)),
        ("P/E (on the latest annual EPS)" if m.get("reduced") or m.get("eps_src") == "annual" else "Trailing P/E", fmt_x(m["pe_ttm"])),
        (f"PEG ({m['peg_source']})", fmt_x(m["peg"], 2)),
        ("Revenue CAGR", "n/a" if m["rev_cagr"] is None else f"{fmt_pct(m['rev_cagr'])} over {m['rev_years']} years"),
        ("Net income CAGR", "n/a" if m["ni_cagr"] is None else f"{fmt_pct(m['ni_cagr'])} over {m['ni_years']} years"),
        ("Latest-quarter revenue growth (Yahoo)", fmt_pct(m["rev_growth_yoy"])),
        ("Net debt / EBITDA", fmt_x(m["nd_ebitda"])),
        ("Stock-based compensation / revenue", fmt_pct(m["sbc_pct"])),
        ("Annual filings with free cash flow", f"{m['fcf_years']} (negative in {m['fcf_neg_years']})"),
        ("Analyst consensus target (reference only)", fmt_price(m["analyst_target"], s)),
    ]
    return pd.DataFrame(items, columns=["Input", "Value"])


def pick_basis(locked=False):
    """The growth-basis switch: a segmented control where Streamlit has one (a horizontal radio on older versions), so
    one tap changes it. Tapping the chosen segment again clears a segmented control; the last choice is put back. While
    'locked' a touch does nothing."""
    ss = st.session_state
    names = list(GROWTH_BASES)
    hint = "How the growth rate is taken from the company's profit and sales history."
    if hasattr(st, "segmented_control"):
        options = dict(format_func=lambda name: name.split(":")[0], key="val_basis", on_change=restore_basis, help=hint,
                       disabled=locked)
        try:
            picked = st.segmented_control("Growth basis", names, width="stretch", **options)
        except Exception:       # noqa: BLE001 - a Streamlit whose segmented control has no width option
            picked = st.segmented_control("Growth basis", names, **options)
    else:
        picked = st.radio("Growth basis", names, format_func=lambda name: name.split(":")[0], key="val_basis",
                          horizontal=True, help=hint, disabled=locked)
    basis = picked if isinstance(picked, str) and picked in GROWTH_BASES else ss.get(VAL_BASIS_LAST, names[0])
    ss[VAL_BASIS_LAST] = basis
    return basis


def show_chip(text, limiting=False):
    show_html(chip_html(text, limiting))


def show_scenario(m, fwd, fcfg, rates=None):
    """The live panel at the top of the Valuation tab: three numbers that stay in view, then the six sliders that move
    them. The numbers are worked out from the same settings the sliders hold, so they change in the very run that a
    slider is released. Nothing here is a new assumption: it is the model that was always on this tab."""
    seed_valuation()        # a no-op when main() has already done it
    rates = rates or default_rates(fcfg)
    t = m.get("ticker") or "this stock"
    held = {k: fcfg[k] for k in VAL_DEFAULTS}
    if rates["r_linked"]:       # a linked required return is not what the slider says, so ask the slider itself
        held["req_return"] = valuation_values()["req_return"]
    at_default = at_defaults(held)
    view = scenario_view(m, fwd, default_scenario(m, fcfg, rates), at_default)
    try:
        view["priced"] = priced_line(m, fcfg, fwd)
    except Exception:  # noqa: BLE001 - an extra line must never stop the panel
        pass
    show_html(scenario_html(view))
    editing = st.toggle(LOCK_LABEL, key=VAL_EDIT, help=LOCK_HELP)
    locked = not editing
    st.caption(LOCK_ON_TEXT if editing else LOCK_OFF_TEXT)
    if editing:
        st.caption(MOVE_TEXT)
    try:
        line = changed_line(held)
        if line:
            st.caption(esc(line))
    except Exception:  # noqa: BLE001 - an extra line must never stop the panel
        pass
    st.slider("Margin of safety", 5, 50, step=5, key="val_mos", format="%d%%", disabled=locked,
              help="How far below fair value the entry price sits. Higher = a lower entry price. It never changes fair "
                   "value or the implied return.")
    st.slider("Required annual return", 8, 20, step=1, key="val_req", format="%d%%", disabled=locked,
              help="What you want to earn each year. Higher = a lower fair value. It never changes the implied return.")
    if rates["r_linked"]:
        show_chip(f"Not used right now: the required return is tied to the 10-year yield ({fmt_rate(rates['req_return'])})")
    pick_basis(locked)
    basis = fcfg["growth_basis"]
    grown = (f"{fwd['g'] * 100:.1f}% growth used for {t}" if abs(fwd["g"] - fwd["g_raw"]) < 1e-12 else
             f"{fwd['g'] * 100:.1f}% growth used for {t} ({fwd['g_raw'] * 100:.1f}% before the 0% floor)" if fwd["g_raw"] < 0 else
             f"{fwd['g'] * 100:.1f}% growth used for {t} ({fwd['g_raw'] * 100:.1f}% before the cap)")
    st.caption(esc(f"{grown}. {basis.split(':')[0]} = {BASIS_HINTS.get(basis.split(':')[0], 'see the methodology')}."))
    note = basis_note(m, fcfg)
    if note:
        show_chip(note)
    limits = growth_limits(m, fcfg, fwd)
    st.slider("Maximum growth assumed", 5, 40, step=1, key="val_gmax", format="%d%%", disabled=locked,
              help="Growth is held at or below this, however fast the company has grown.")
    show_chip(limits["max_growth"][1], limits["max_growth"][0])
    st.slider("Target PEG for the exit multiple", 0.8, 2.5, step=0.1, key="val_peg", format="%.1f", disabled=locked,
              help="Sets the exit P/E as this number x growth. The exit P/E never goes above today's P/E.")
    show_chip(limits["target_peg"][1], limits["target_peg"][0])
    st.slider("Maximum exit P/E", 12, 45, step=1, key="val_pe", format="%dx", disabled=locked,
              help="The exit P/E never goes above this.")
    show_chip(limits["max_pe"][1], limits["max_pe"][0])
    st.button("Reset to defaults", key="val_reset", on_click=reset_valuation, disabled=at_default or locked)


def seed_horizon():
    """Give every what-if input its default before it is first drawn."""
    for key, default in LH_UI_DEFAULTS.items():
        st.session_state.setdefault(key, default)


def show_horizon(m, fwd, fcfg):
    """The long-horizon what-if: four inputs of your own and what they give. The model's own numbers are not touched."""
    seed_horizon()
    s = m["sym"]
    st.caption("For a company you expect to keep growing fast. You choose how fast, for how long and what the shares will trade "
               "at in the end. Nothing here changes the entry price or any score.")
    editing = st.toggle(LOCK_WHATIF_LABEL, key=LH_EDIT, help=LOCK_WHATIF_HELP)
    locked = not editing
    st.caption(LOCK_WHATIF_ON_TEXT if editing else LOCK_WHATIF_OFF_TEXT)
    years = st.radio("Years ahead", list(LH_YEARS), horizontal=True, key="lh_years", disabled=locked)
    g0 = st.slider("Growth in year 1", 0, 80, step=1, key="lh_g0", format="%d%%", disabled=locked)
    gt = st.slider("Growth in the last year", 0, 20, step=1, key="lh_gt", format="%d%%", disabled=locked)
    pe = st.slider("Exit P/E after those years", 8, 45, step=1, key="lh_pe", format="%dx", disabled=locked)
    ui = lh_settings({"lh_years": years, "lh_g0": g0, "lh_gt": gt, "lh_pe": pe})
    case = horizon_case(m, fcfg, ui["years"], ui["g0"], ui["gt"], ui["pe"])
    need = horizon_needed_growth(m, fcfg, ui["years"], ui["gt"], ui["pe"])
    show_html(rng_tiles_html([
        ("Fair value today", fmt_price(case["fair"], s), [f"price now {fmt_price(m['price'], s)}"]),
        ("Entry price", fmt_price(case["entry"], s), [f"{fcfg['mos'] * 100:.0f}% margin of safety"]),
        ("Return a year", fmt_ret(case["implied"]), [f"to year {case['years']}"])]))
    for line in horizon_notes(m, fwd, fcfg, case, need):
        st.caption(esc(line))


def show_lookback(m, fcfg):
    """The look-back panel: what the price needed at each recent year-end against what the earnings did. It asks Yahoo for the price history
    only when its box is ticked, and a failed request is not repeated on every slider release: it waits until the box is ticked again."""
    st.caption(esc(LB_INTRO))
    if not st.checkbox(LB_ASK, key="lb_on"):
        st.session_state.pop("lb_failed", None)
        return
    src = m.get("lb_src")
    if not src:
        facts = m.get("lb_facts")
        say("info", lookback_gap_text(facts))
        detail = lookback_gap_detail(facts)
        if detail:
            st.caption(esc(detail))
        return
    derived = src.get("eps_from") == "ni_shares"
    if st.session_state.get("lb_failed") == m["ticker"]:
        got = {"status": "no_history", "error": st.session_state.get("lb_error") or ""}
    else:
        with st.spinner("Fetching the price history..."):
            got = collect_lookback(m, fcfg, src)
        if got["status"] == "no_history":
            st.session_state["lb_failed"], st.session_state["lb_error"] = m["ticker"], got["error"]
    if got["status"] == "mismatch":
        say("info", f"The price is in {m.get('currency')} but the statements are in {m.get('fin_currency')}, so a P/E would mix two "
                    "currencies. The look-back is skipped.")
    elif got["status"] == "few":
        say("info", f"Yahoo gave fewer than two years of annual {'net income' if derived else 'EPS'}, so there is no year to look back on.")
    elif got["status"] == "no_history":
        say("info", f"Yahoo sent no usable price history just now ({got['error'] or 'no reason given'}), so the look-back cannot be built. "
                    "Untick the box and tick it again later to try once more.")
    else:
        show_html(lookback_strip_html(got["rows"], m["sym"]))
        line = lookback_counts_line(got["counts"])
        if line:
            st.caption(esc(f"{line} {LB_SMALL}"))
        if derived:
            st.caption(esc(LB_DERIVED + (LB_DERIVED_CF if src.get("ni_from") == "cash-flow statement" else "")))
        st.caption(esc(LB_HOW))
        if lookback_has_price_lines(got["rows"]):
            st.caption(esc(LB_PRICE_NOTE))
        for note in got["notes"]:
            st.caption(esc(note))
        st.caption(esc(LB_LIMITS_NI if derived else LB_LIMITS))


def show_views(m, fwd, fcfg):
    """The three valuation views under the live panel: what the price needs, bear/base/bull, and the long-horizon what-if."""
    show_html('<div class="sa-h">What the price needs</div>')
    st.caption(esc(priced_note(m, fcfg, fwd)))
    show_html('<div class="sa-h">Bear, base and bull</div>')
    show_html(spread_html(spread_cases(m, fcfg, fwd), m["sym"]))
    st.caption(esc(spread_note()))
    with st.expander("Long-horizon what-if (for fast growers)"):
        show_horizon(m, fwd, fcfg)
    with st.expander("Look-back: what the price needed then, and what came"):
        try:
            show_lookback(m, fcfg)
        except Exception as exc:  # noqa: BLE001 - the look-back is an extra: it must never stop the other views
            say("info", f"The look-back could not be built ({type(exc).__name__}). The numbers above are unaffected.")


def eps_source_note(m):
    """One sentence when the trailing EPS did not come straight from Yahoo's trailingEps, else an empty string."""
    how = EPS_SOURCES.get(m.get("eps_src"))
    if not how or m.get("eps_ttm") is None:
        return ""
    note = f"Trailing EPS of {fmt_price(m['eps_ttm'], m['sym'])} is {how}."
    if m.get("eps_src") == "annual":
        note += " For a company whose earnings are growing fast it can differ a lot from the trailing figure, so treat the valuation as rough."
    return note


def received_line(m):
    """For the day no valuation can be made: the four numbers it starts from, as the app holds them, with 'missing' where Yahoo sent
    none. Empty for the currency mismatch, which has its own explanation."""
    if m.get("currency_mismatch"):
        return ""
    s, fs = m["sym"], m["fin_sym"]

    def money(v, sym, big=False):
        if v is None:
            return "missing"
        return ("-" if v < 0 else "") + (fmt_big(abs(v), sym) if big else fmt_price(abs(v), sym))

    pe = "missing" if m.get("pe_ttm") is None else fmt_x(m["pe_ttm"])
    first = (f"What the app received for {m.get('ticker') or 'this stock'}: price {money(m.get('price'), s)}, trailing EPS "
             f"{money(m.get('eps_ttm'), s)}, trailing P/E {pe}, net income (TTM) {money(m.get('ni_ttm'), fs, True)}. ")
    if m.get("half"):
        return first + ("Yahoo's answer was incomplete, and it was still incomplete when the app asked again a few seconds later, so the "
                        "app did not keep it. Tap Run audit again in a few minutes. The Inputs tab lists everything it received.")
    return first + ("If one of them is missing for a company that earns money, Yahoo's answer was probably incomplete. The app keeps "
                    "Yahoo's answers for an hour, so try again later, or reboot the app from Manage app to clear them. The Inputs tab "
                    "lists everything it received.")


def show_forward(m, fwd, msg, cfg, rates=None, fixed=None):
    if fwd is None:
        say("info", msg)
        try:
            line = received_line(m)
            if line:
                st.caption(esc(line))
        except Exception:  # noqa: BLE001 - an extra line must never stop the Valuation tab
            pass
        return
    s, fs = m["sym"], m["fin_sym"]
    floor = cfg.get("min_pe", MIN_PE)
    floor_txt = f"{floor:.0f}" if floor == MIN_PE else f"{floor:.1f}"
    st.caption("Illustrative model, not a forecast. Every assumption is listed below, and the sliders change them.")
    try:
        note = eps_source_note(m)
        if note:
            st.caption(esc(note))
    except Exception:  # noqa: BLE001 - an extra line must never stop the Valuation tab
        pass
    if rates is not None:  # a rate link that fell back to the fixed values is never silent
        for note in rates["notes"]:
            say("warning", note)
        for line in rates["lines"]:
            st.caption(esc(line))
    if fixed is not None:
        st.caption(esc(
            f"For comparison, the fixed assumptions ({fmt_rate(fixed['req_return'])} required return, {fixed['min_pe']:.0f}x floor) "
            f"would give a fair value of {fmt_price(fixed['fair'], s)} and a max entry price of {fmt_price(fixed['entry'], s)}."
        ))
    show_scenario(m, fwd, cfg, rates)
    st.caption(esc(
        f"Entry price = fair value less the margin of safety. Implied return is the price return only (dividends "
        f"excluded), if the year-2 price is reached. Analyst consensus target, for reference only and never used: "
        f"{fmt_price(m['analyst_target'], s)}."))
    try:
        show_views(m, fwd, cfg)
    except Exception as exc:  # noqa: BLE001 - an optional extra must never stop the Valuation tab
        say("info", f"The extra valuation views could not be built ({type(exc).__name__}). The numbers above are unaffected.")
    df = pd.DataFrame({
        "Period": ["Today (TTM)", "Year 1", "Year 2"],
        "EPS": [fmt_price(x, s) for x in fwd["eps"]],
        "Net profit": [fmt_big(x, fs) for x in fwd["ni"]],
        "P/E applied": [fmt_x(m["pe_ttm"]), fmt_x(fwd["mult"]), fmt_x(fwd["mult"])],
        "Price (today) / target": [fmt_price(x, s) for x in fwd["prices"]],
    })
    st.dataframe(df, hide_index=True)
    st.caption(esc(
        f"Growth used: {fwd['g'] * 100:.1f}% (basis: {cfg['growth_basis'].split(':')[0].lower()}; raw {fwd['g_raw'] * 100:.1f}%, "
        f"floored at 0 and capped at {cfg['max_growth'] * 100:.0f}%). Year-2 growth fades to {EPS_GROWTH_FADE:.0%} of that. "
        f"Exit P/E = lower of today's P/E and the PEG-implied P/E ({cfg['target_peg']:.1f} x growth, between {floor_txt} "
        f"and {cfg['max_pe']:.0f}), so the multiple can stay flat or shrink but never expands. Fair value discounts "
        f"the year-2 price at {fmt_rate(cfg['req_return'])} a year; the margin of safety is {cfg['mos'] * 100:.0f}%. "
        "Because growth is capped and the multiple cannot expand, high-multiple growth stocks will usually sit above "
        "the entry price. Read it as what you would have to believe, not as a price target."
    ))
    bars = pd.DataFrame({
        "Item": ["Today", "Year 1", "Year 2", "Fair value", "Entry price"],
        "Value": [fwd["prices"][0], fwd["prices"][1], fwd["prices"][2], fwd["fair"], fwd["entry"]],
    })
    fig = px.bar(bars, x="Item", y="Value", text=bars["Value"].map(lambda v: f"{v:,.2f}"), title="Price vs model values")
    show_chart(style_chart(fig, 300))
    if rates is not None:
        show_rate_sensitivity(m, cfg, rates)


def show_rate_sensitivity(m, fcfg, rates):
    rows = rate_sensitivity(m, fcfg, rates)
    base = next((r for r in rows if r["d"] == 0), None)
    if base is None or len(rows) < 3:
        return
    s = m["sym"]
    with st.expander("Sensitivity to interest rates"):
        st.caption(esc(
            "What the model's fair value would be if rates were higher or lower than assumed. Each step moves the "
            "required return one for one" + (", and the exit-multiple floor with it." if rates["floor_linked"]
                                              else " (the exit-multiple floor stays fixed because it is not rate-linked).")
        ))
        df = pd.DataFrame({
            "Rates vs the model": ["As modelled" if r["d"] == 0 else f"{r['d'] * 100:+.0f} pt" for r in rows],
            "Required return": [fmt_rate(r["r"]) for r in rows],
            "Exit-multiple floor": [f"{r['floor']:.1f}x" for r in rows],
            "Fair value today": [fmt_price(r["fair"], s) for r in rows],
            "Max entry price": [fmt_price(r["entry"], s) for r in rows],
            "Fair value vs modelled": [f"{(r['fair'] / base['fair'] - 1) * 100:+.1f}%" for r in rows],
        })
        st.dataframe(df, hide_index=True)


STATUS_ICON = {"ok": "🟢", "watch": "🟡", "risk": "🔴", "na": "⚪"}


def show_stress(rows):
    st.caption("Information only. These tests do not change the score, the label or the safety gates. "
               "Green is comfortable, yellow is worth a look, red is a weak spot, white means no data. "
               "The cut-offs are rules of thumb, not calibrated.")
    for r in rows:
        st.markdown(esc(f"{STATUS_ICON[r['status']]} **{r['name']}.** {r['reading']}"))
        st.caption(esc(r["detail"]))


def show_risks(risks, m):
    """The Hidden risks tab: the nine checks, then what no statement can show for this market. Information only."""
    st.subheader("Beyond the balance sheet")
    st.caption(esc(RISK_INTRO))
    if risks is None:
        say("info", "These checks could not be worked out from the data Yahoo returned. The rest of the screen is unaffected.")
    else:
        for note in risks["notes"]:
            say("info", note)
        c = risks["counts"]
        st.markdown(f"**{c['look']} look closer · {c['ok']} nothing unusual · {c['na']} cannot be checked**")
        show_html(risk_rows_html(risks["rows"]))
        if risks.get("latest"):
            st.caption(esc(f"Worked out from the annual statements Yahoo holds, the newest for the year to {risks['latest']}."))
    st.caption(esc(RISK_STRESS_POINTER))
    intro, items = RISK_BLIND.get(market_for(m), RISK_BLIND[None])
    st.subheader("What no statement here can show")
    st.caption(esc(intro))
    for what, where in items:
        st.markdown(esc(f"- **{what}.** {where}"))
    with st.expander("How these are worked out, and what the research says"):
        for line in RISK_HELP:
            st.markdown(esc(f"- {line}"))
        st.caption(esc(RISK_RESEARCH))


def macro_dataframe(rows):
    return pd.DataFrame([{
        "Indicator": r["label"],
        "Reading": r["disp"],
        "As of": r["as_of"] or "-",
        "Source": r["source"] or "-",
        "Caution when": r["rule"] or "-",
        "Caution?": "-" if r["signal"] is None else ("yes" if r["signal"] else "no"),
    } for r in rows])


def show_macro_market(title, rows, y10, mc, market):
    active = sum(1 for r in rows if r["signal"] is True)
    known = sum(1 for r in rows if r["signal"] is not None)
    st.subheader(title)
    st.markdown(f"**{active} of {known} caution signals active.**" if known else "**No caution signal could be read.**")
    show_html(macro_rows_html(rows))
    with st.expander(f"{title}: table view"):
        st.dataframe(macro_dataframe(rows), hide_index=True)
    if y10 is not None:
        r = linked_required_return(y10, mc["erp"])
        g = mc["g_us"] if market == "US" else mc["g_in"]
        st.caption(esc(
            f"If the rate links are ticked in the screen, a stock priced in this market would use a required return of "
            f"{fmt_rate(r)} and an exit-multiple floor of {linked_floor(r, g):.1f}x, instead of the fixed required return "
            f"and the fixed {MIN_PE:.0f}x floor."
        ))


def show_macro_panel(data, mc):
    st.subheader("Macro backdrop")
    st.caption("Descriptive readings of the market today. They are not forecasts, they do not change any score, and "
               "the caution rules are rules of thumb, not calibrated.")
    show_macro_market("United States", data["us"], data["y10"]["US"], mc, "US")
    show_macro_market("India", data["in"], data["y10"]["IN"], mc, "IN")
    if data["errors"]:
        with st.expander("Data that could not be loaded"):
            for err in data["errors"]:
                st.caption(esc(err))
    st.caption(f"Fetched {data['fetched_at']}. Yahoo Finance and FRED (St. Louis Fed) are free sources and can be delayed "
               "or briefly unavailable. India's policy rate, bond yield and inflation are typed in by you.")


def fmt_ret(v):
    """A price return as '+4.1%' (never '-0.0%')."""
    return "n/a" if v is None else f"{round(v * 100, 1) + 0.0:+.1f}%"


def fmt_gap(v):
    """A gap between two returns as '+4.1 pts'."""
    return "n/a" if v is None else f"{round(v * 100, 1) + 0.0:+.1f} pts"


def ctx_returns_frame(ctx):
    labels = [lab for lab, _ in CTX_WINDOWS]
    rows = [{"Series": d["label"], **{lab: fmt_ret(d["ret"][lab]) for lab in labels}, "As of": d["as_of"]}
            for d in (ctx["stock"], ctx["sector"], ctx["bench"]) if d]
    for name, key in (("Sector minus market", "sector_vs_market"), ("Stock minus sector", "stock_vs_sector")):
        gaps = ctx["gaps"].get(key)
        if gaps:
            rows.append({"Series": name, **{lab: fmt_gap(gaps.get(lab)) for lab in labels}, "As of": ""})
    return pd.DataFrame(rows)


def ctx_trend_frame(ctx):
    rows = []
    for d in (ctx["stock"], ctx["sector"], ctx["bench"]):
        t = d["trend"] if d else None
        if t:
            rows.append({
                "Series": d["label"], "Vs 50-day average": fmt_ret(t["vs_ma50"]), "Vs 200-day average": fmt_ret(t["vs_ma200"]),
                "From 52-week high": "n/a" if t["from_high"] is None else _gap(t["from_high"] * 100),
                "Position in 52-week range": "n/a" if t["range_pos"] is None else f"{t['range_pos'] * 100:.0f}%",
            })
    return pd.DataFrame(rows)


def ctx_episode_frame(rows):
    return pd.DataFrame([{
        "Episode": f"{r['name']} ({r['start']} to {r['end']})", "Market": fmt_ret(r["market"]),
        "Sector": fmt_ret(r["sector"]), "Stock": fmt_ret(r["stock"]), "Sector minus market": fmt_gap(r["sector_vs_market"]),
    } for r in rows])


def ctx_board_frame(board):
    return pd.DataFrame([{
        "Sector": r["label"], "Symbol": r["symbol"], **{lab: fmt_ret(r["ret"][lab]) for lab, _ in CTX_WINDOWS},
        "3M vs market": fmt_gap(r["rel"]["3M"]), "12M vs market": fmt_gap(r["rel"]["12M"]),
        "This stock's sector": "◀" if r["is_this"] else "",
    } for r in board])


def ctx_tape_frame(tape):
    rows = []
    for key, name in (("defensive", "Defensive average"), ("cyclical", "Cyclical average")):
        g = tape[key]
        rows.append({"Group": f"{name} ({g['used']} of {g['of']} series)",
                     **{lab: fmt_ret(g["avg"][lab]) for lab, _ in CTX_WINDOWS}})
    rows.append({"Group": "Defensive minus cyclical", **{lab: fmt_gap(tape["diff"][lab]) for lab, _ in CTX_WINDOWS}})
    return pd.DataFrame(rows)


def ctx_since_frame(ctx):
    rows = []
    for key, name in (("stock", "stock"), ("sector", "sector"), ("bench", "bench")):
        d, info = ctx["since"].get(key), ctx.get(name)
        if d and info:
            rows.append({"Series": info["label"], "First close on or after the date": d["from"],
                         "Return since": fmt_ret(d["ret"]),
                         "Highest close since": f"{d['high_date']} ({fmt_ret(d['high_ret'])})",
                         "Latest vs that high": fmt_ret(d["off_high"])})
    return pd.DataFrame(rows)


def ctx_ownership_frame(info, price, sym):
    pct = lambda v: "n/a" if v is None else f"{v * 100:.1f}%"
    mean, n, target = info.get("analyst_mean"), info.get("analyst_n"), info.get("target")
    rows = [
        ("Held by insiders", pct(info.get("insiders"))),
        ("Held by institutions", pct(info.get("institutions"))),
        ("Short interest, share of float", pct(info.get("short_float"))),
        ("Short interest, days to cover", "n/a" if info.get("short_days") is None else f"{info['short_days']:.1f}"),
        ("Analyst consensus (1 = strong buy, 5 = sell)",
         f"{mean:.1f} from {n:.0f} analysts" if mean is not None and n is not None and n >= 3 else "n/a"),
        ("Mean analyst price target (reference only)",
         "n/a" if target is None else fmt_price(target, sym) + (f" ({(target / price - 1) * 100:+.0f}% vs price)" if price else "")),
    ]
    return pd.DataFrame(rows, columns=["Figure", "Yahoo reading"])


def headline_line(item):
    """One markdown bullet for a headline. Brackets in the title are swapped for parentheses so they cannot break the
    link, and the URL was made safe in parse_news."""
    title = item["title"].replace("[", "(").replace("]", ")")
    bits = [item["date"] or "undated", f"[{title}]({item['url']})" if item["url"] else title]
    if item["publisher"]:
        bits.append(item["publisher"])
    if item["tags"]:
        bits.append("_" + ", ".join(item["tags"]) + "_")
    return "- " + " · ".join(bits)


def show_context(ctx, m, filings=None):
    s = m["sym"]
    st.caption(esc(CTX_NOTE))
    for note in ctx["notes"]:
        say("info", note)
    if ctx["proxy"] and ctx["sector"] is None:
        say("info", f"The sector series {ctx['proxy']} could not be loaded, so the sector rows are missing.")

    lines = ctx_glance(ctx)
    if lines:
        st.markdown("**At a glance**")
        for line in lines:
            st.markdown(esc(f"- {line}"))

    st.subheader("Price moves")
    st.caption("Price only (dividends are not added back, so high-dividend sectors look weaker than their total return). "
               "1M, 3M, 6M and 12M are 21, 63, 126 and 252 trading days.")
    returns = ctx_returns_frame(ctx)
    if len(returns):
        st.dataframe(returns, hide_index=True)
    else:
        say("info", "No price history could be loaded for this stock.")

    trend = ctx_trend_frame(ctx)
    if len(trend):
        st.subheader("Trend health")
        st.dataframe(trend, hide_index=True)
        st.caption("Position in the 52-week range: 0% is the lowest close of the year, 100% the highest. "
                   "A series with under a year of history shows its range since the history begins."
                   if any(d and not d["trend"]["full_year"] for d in (ctx["stock"], ctx["sector"], ctx["bench"]))
                   else "Position in the 52-week range: 0% is the lowest close of the year, 100% the highest.")

    if ctx["since"]:
        st.subheader(f"Since {ctx['since']['date']}")
        st.caption("How far the price has moved since the date you entered under Settings, and how much of that is still held.")
        st.dataframe(ctx_since_frame(ctx), hide_index=True)
        d_stock, d_sector = ctx["since"]["stock"], ctx["since"]["sector"]
        if d_stock and d_sector:
            st.caption(f"Stock minus sector over the same period: {fmt_gap(d_stock['ret'] - d_sector['ret'])}.")

    if ctx["episodes"]:
        st.subheader("How the sector held up in past sell-offs")
        st.caption("From the market's closing peak to its closing low in each episode; the dates are found from the market "
                   "series itself. A sector return less negative than the market's means it fell less. Each sell-off has "
                   "its own cause, so what happened in one is only a loose guide to the next. n/a means the fund or "
                   "stock did not exist yet, or Yahoo has no data for it.")
        st.dataframe(ctx_episode_frame(ctx["episodes"]), hide_index=True)

    if ctx["board"]:
        st.subheader("Sector leaderboard")
        st.caption("Every sector, ranked by its 3-month return relative to the market. Price only.")
        st.dataframe(ctx_board_frame(ctx["board"]), hide_index=True)
        names = {sym: label for label, sym in (CTX_US_BOARD if ctx["market"] == "US" else CTX_IN_BOARD)}
        groups = CTX_TAPE[ctx["market"]]
        st.markdown("**Defensive versus cyclical**")
        st.dataframe(ctx_tape_frame(ctx["tape"]), hide_index=True)
        st.caption(esc(
            f"Defensive: {', '.join(names[x] for x in groups['defensive'])}. Cyclical: {', '.join(names[x] for x in groups['cyclical'])}. "
            "Equal-weighted averages of the series that loaded. This shows whether money has recently favoured the safer "
            "sectors or the growth-sensitive ones. It describes the past; it does not predict a recession or a boom."))
        st.caption("A fund or index covers a whole sector. A narrower theme (off-price retail, say) can move differently, so "
                   "type a narrower symbol under Settings (Context tab) if you want to compare against one.")

    if ctx["info"]:
        st.subheader("Ownership and positioning")
        st.dataframe(ctx_ownership_frame(ctx["info"], m["price"], s), hide_index=True)
        st.caption("Current snapshot from Yahoo Finance. Yahoo does not show how these figures have changed, and some "
                   "(especially short interest for Indian stocks) are often missing.")

    if m.get("ctx_alloc") is not None:
        show_alloc(m["ctx_alloc"])
    if filings is not None:
        show_filings(filings)

    st.subheader("Recent headlines")
    if ctx["news"] is None:
        say("info", "Headlines could not be loaded from Yahoo Finance just now.")
    elif not ctx["news"]:
        st.caption("Yahoo returned no recent headlines for this ticker.")
    else:
        for item in ctx["news"]:
            st.markdown(esc(headline_line(item)))
        st.caption("The topic words in italics are keyword matches on the headline text, shown only to help you scan. They "
                   "are not an assessment of the news. Read the story and the company's own announcement before drawing a "
                   "conclusion.")

    with st.expander("Checklist for your own research on a catalyst"):
        st.caption("News about a government stake, a big customer or a takeover can matter. A screen like this one cannot "
                   "see it coming, so these are the questions to answer yourself.")
        for line in CTX_CHECKLIST:
            st.markdown(esc(f"- {line}"))

    if ctx["errors"]:
        with st.expander("Data that could not be loaded"):
            for err in ctx["errors"]:
                st.caption(esc(err))
    st.caption(f"Fetched {ctx['fetched_at']}. Prices and headlines come from Yahoo Finance, a free and unofficial source "
               "that can be delayed, incomplete or briefly unavailable. If a fund or index returns nothing, it is listed "
               "under 'Data that could not be loaded'.")


def alloc_frame(a):
    shown = {"chg": fmt_ret, "pct": lambda v: fmt_pct(v, 1), "x": lambda v: fmt_x(v, 1)}
    return pd.DataFrame([{"Measure": label, **{d: shown[kind](a["values"][key].get(d)) for d in a["dates"]}}
                         for key, label, kind in ALLOC_ROWS])


def show_alloc(a):
    st.subheader("Capital allocation")
    st.caption("How the company has been investing and paying for it, worked out from the annual statements Yahoo "
               "provides (newest year first). Information only: it is not part of the score.")
    if not a.get("dates"):
        for note in a.get("notes") or []:
            say("info", note)
        return
    if a["glance"]:
        st.markdown("**In brief**")
        for line in a["glance"]:
            st.markdown(esc(f"- {line}"))
    st.dataframe(alloc_frame(a), hide_index=True)
    for note in a["notes"]:
        st.caption(esc(note))
    with st.expander("How these are worked out, and what the research says"):
        for line in ALLOC_HELP:
            st.markdown(esc(f"- {line}"))
        st.caption(esc(ALLOC_RESEARCH))


FILINGS_MESSAGES = {
    "not_us": "SEC filings cover US-registered companies. This app does not fetch exchange announcements for Indian or "
              "other non-US stocks, so for those read the company's own announcements on its investor-relations page "
              "and in the exchange's announcements section.",
    "needs_contact": "To list this company's filings, type a contact email in the first box under Settings "
                     "and tap Run audit again. The SEC asks every automated request to carry one. It is sent "
                     "to the SEC only, and kept only for this session.",
    "bad_contact": "The contact email under Settings does not look like an email address, so nothing was sent to the SEC.",
    "error": "The SEC filings could not be loaded just now. The rest of this tab is unaffected. A refusal (HTTP 403) "
             "usually means the SEC did not accept the contact email or is limiting requests, so check the address "
             "and try again in a minute.",
}
FILINGS_INTRO = (
    "Form 8-K is how US companies report significant events, generally within four business days: agreements, "
    "completed acquisitions, restructuring, equity sales, changes of auditor or officers and so on. This lists what "
    "was filed, newest first. It does not say whether an event is good or bad news, and an expansion announcement "
    "often sits under the catch-all items (7.01 and 8.01) or in a press release attached to the filing, so open the "
    "filing before drawing a conclusion. Information only. Source: SEC EDGAR."
)


def filings_counts_frame(fl):
    rows = []
    for c in fl["counts"]:
        name, group = FILING_ITEMS.get(c["code"], (f"Item {c['code']} (not described in this app)", "Other"))
        rows.append({"Item": c["code"], "What it covers": name, "Group": group, "Filings": c["n"], "Latest": c["latest"],
                     "Read first": "Yes" if c["code"] in FILING_READ_FIRST else ""})
    return pd.DataFrame(rows)


def filing_line(r):
    """One markdown bullet for a filing. Every piece is checked or comes from the app's own tables."""
    codes = [c for c in (r["items"] or []) if c != "9.01"]
    if r["form"] == "6-K":
        what = "foreign-company report (no item codes; open it to see what it covers)"
    elif r["items"] is None:
        what = "item codes not available"
    elif not codes:
        what = "exhibits only"
    else:
        what = "; ".join(f"{c} {FILING_ITEMS[c][0] if c in FILING_ITEMS else '(not described in this app)'}"
                         for c in codes)
    bits = [r["date"], r["form"], what]
    if r["items_from"] == "text":
        bits.append("_read from the filing text_")
    if r.get("after"):
        bits.append("_after your date_")
    if r["url"]:
        bits.append(f"[open]({r['url']})")
    return "- " + " · ".join(bits)


def show_filings(fl):
    st.subheader("Company filings (SEC EDGAR)")
    status = fl.get("status")
    if status in FILINGS_MESSAGES and status != "error":
        say("info", FILINGS_MESSAGES[status])
        return
    if status == "not_found":
        say("info", f"The SEC's company list has no entry for {fl.get('ticker') or 'this ticker'}. It may not be "
                    "registered with the SEC, or Yahoo may use a different symbol.")
        return
    if status != "ok":
        say("info", FILINGS_MESSAGES["error"])
        for err in fl.get("errors") or []:
            st.caption(esc(err))
        return

    st.caption(esc(FILINGS_INTRO))
    who = plain(fl.get("name"))
    if who:
        st.caption(esc(f"SEC record: {who}."))
    lines = filings_glance(fl)
    if lines:
        st.markdown("**In brief**")
        for line in lines:
            st.markdown(esc(f"- {line}"))
    if fl["short_coverage"]:
        st.caption(esc(f"The list the SEC provides starts on {fl['coverage_start']}, so nothing earlier is shown here "
                       "(for a recently listed company that is expected)."))
    if not fl["rows"]:
        st.caption(esc(f"No Form 8-K or 6-K filings are listed since {fl['window_start']}."))
    else:
        if fl["counts"]:
            st.dataframe(filings_counts_frame(fl), hide_index=True)
            st.caption(f"Counts cover 8-K reports filed since {fl['window_start']}. Amendments (8-K/A) are listed but not "
                       "counted, and Item 9.01 (exhibits) is left out. \"Read first\" is the app's own shortlist of item "
                       "types that deserve a careful look, not a verdict.")
        rows = fl["rows"]
        st.markdown(f"**Filings since {fl['window_start']}**" + (f" ({fl['n_window']} in all, newest {len(rows)} listed)"
                                                                if fl["n_window"] > len(rows) else ""))
        for r in rows[:FILINGS_SHOWN_FIRST]:
            st.markdown(esc(filing_line(r)))
        if len(rows) > FILINGS_SHOWN_FIRST:
            with st.expander(f"Older filings in this period ({len(rows) - FILINGS_SHOWN_FIRST})"):
                for r in rows[FILINGS_SHOWN_FIRST:]:
                    st.markdown(esc(filing_line(r)))
    if fl["text_read"] or fl["text_unread"]:
        total = fl["text_read"] + fl["text_unread"]
        st.caption(esc(
            f"The SEC's list gave no item codes for {total} filing{'s' if total != 1 else ''}. "
            + (f"For {fl['text_read']} of them the codes were read from the filing text, which is a best-effort reading"
               if fl["text_read"] else "None of them could be read from the filing text")
            + (f"; for the other {fl['text_unread']} no codes could be read." if fl["text_read"] and fl["text_unread"]
               else "." if fl["text_read"] else ".")))
    for err in fl["errors"]:
        st.caption(esc(err))
    if fl.get("browse_url"):
        st.markdown(f"[All of this company's filings on EDGAR]({fl['browse_url']})")
    st.caption(esc(f"Fetched {fl['fetched_at']} from the SEC's public EDGAR service."))


# ---- the Filing notes strip (version 2.6): a few tap-open rows at the top of a US result. Display only.
NOTES_FOOT = (
    "From the company's 8-K filings since {start}, by the SEC's own item codes. Information only: it never changes a "
    "score, an entry price or a rating. An item can be routine or serious, so open the filing. Commitments, guarantees "
    "and other obligations in the notes of the 10-K and 10-Q are not read here, and news that is not in a filing is "
    "not seen."
)
NOTES_STATUS = {
    "not_us": "Filing notes cover US-registered companies only. For this stock, read the company's own announcements on "
              "its investor-relations page and in the exchange's announcements section.",
    "needs_contact": "Filing notes are off until the SEC has a contact email: type one in the first box under Settings (just "
                     "below Run audit) or set SEC_CONTACT in the app's secrets, then tap Run audit again. They point at "
                     "restatement notices, "
                     "auditor changes, impairments, listing notices, defaults and recent officer or director changes in a "
                     "US company's SEC filings. To hide this line, untick Include recent SEC filings under Settings "
                     "(Context tab).",
    "needs_contact_secret": "Filing notes are off in this mode because it has no box for the SEC contact email. Set "
                            "SEC_CONTACT in the app's secrets, or run the company on the Stocks screen, where the email can "
                            "be typed in the first box under Settings.",
    "bad_contact": "Filing notes: the contact email does not look like an email address, so nothing was sent to the SEC.",
    "not_found": "Filing notes: the SEC's company list has no entry for {ticker}. It may not be registered with the SEC, "
                 "or Yahoo may use a different symbol.",
    "error": "Filing notes could not be loaded just now (the SEC's service may be busy). The rest of the page is "
             "unaffected. Tap Run audit again in a minute.",
}


def filing_notes_html(notes, start):
    """The notes as tap-open rows (the same rows as the pillar list). Everything that is not fixed text in this file goes
    through h(). The block holds no links, because the app's HTML blocks never do: they sit on one plain line below."""
    rows = []
    for n in notes:
        kind, badge = ("mixed", "Read first") if n["tier"] == "first" else ("insufficient", "Note")
        s = "" if n["n"] == 1 else "s"
        span = f"since {start}" if n["back"] is None else f"in the last {n['back']} days"
        sub = f"Item {n['code']} · newest {n['latest']} · {n['n']} filing{s} {span}"
        head = (f'<div class="sa-rt"><div><span class="sa-pn">{h(n["title"])}</span><div class="sa-pm">{h(sub)}</div></div>'
                f'<span class="sa-sc">{h(badge)}</span><span class="sa-chev">&rsaquo;</span></div>')
        rows.append(f'<details class="sa-row sa-{kind}"><summary>{head}</summary><div class="sa-note">{h(n["why"])}</div></details>')
    return f'<div class="sa-h">Filing notes</div><div class="sa-rows">{"".join(rows)}</div>'


def sec_archive_link(url):
    """The address when it is a filing document in the SEC's own archive, else None. Checked piece by piece, so it is safe
    inside a markdown link (no space, bracket, parenthesis or quote can get through)."""
    if isinstance(url, str) and re.fullmatch(
            r"https://www\.sec\.gov/Archives/edgar/data/[0-9]{1,10}/[0-9]{18}/[A-Za-z0-9][A-Za-z0-9_.\-]{0,120}", url):
        return url
    return None


def filing_notes_links(notes):
    """One markdown line of links, one per note, to the newest filing behind it. '' when no note has a usable address."""
    links = []
    for n in notes:
        if not isinstance(n, dict):
            continue
        url, code, day = sec_archive_link(n.get("url")), n.get("code"), n.get("latest")
        if url and isinstance(code, str) and code in NOTE_TEXT and isinstance(day, str) and _clean_day(day) == day:
            links.append(f"[{code}, {day}]({url})")
    return ("Newest filing behind each note, on the SEC's site: " + " · ".join(links)) if links else ""


def notes_start(fl):
    """The day the strip's reading really starts: the filings window, or the day the SEC's list begins when that is later
    (a recently listed company, or a heavy filer whose list is cut short)."""
    start, first = fl.get("window_start"), fl.get("coverage_start")
    if fl.get("short_coverage") and isinstance(start, str) and isinstance(first, str) and first > start:
        return first
    return start


def notes_short_line(fl):
    """The sentence that says so, or '' when the whole window was covered."""
    start = notes_start(fl)
    return f" The SEC's list for this company starts on {start}, so nothing earlier was checked." if start != fl.get("window_start") else ""


def filing_notes_quiet(fl):
    """The one line shown when no note applies, or when the list cannot be checked. It never says 'all clear'."""
    forms, start = fl.get("forms") or {}, notes_start(fl)
    if not forms.get("8-K") and forms.get("6-K"):
        return ("Filing notes: this company files 6-K reports, which carry no item codes, so restatement notices, auditor "
                "changes and the like cannot be picked out here. The list of its filings is on EDGAR.")
    if not fl.get("n_window"):
        return f"Filing notes: no 8-K filings are listed since {start}."
    line = (f"Filing notes: nothing on the read-first list (restatement notices, auditor changes, impairments, listing "
            f"notices, defaults) in this company's 8-K filings since {start}, and no recent officer or director change "
            "or new financial obligation.")
    unread = fl.get("text_unread") or 0
    if unread:
        line += f" {unread} filing{'s' if unread != 1 else ''} had no item codes that could be read, so {'they' if unread != 1 else 'it'} could not be checked."
    return line + " Commitments and guarantees in the notes of the 10-K and 10-Q are not read here." + notes_short_line(fl)


def show_filing_notes(fl, typed_email_possible=True):
    """The strip itself. fl is what collect_filings returned (None when the filings box is unticked). Display only.
    typed_email_possible is False in the Pre-profit mode, which has no Settings field for the SEC contact email."""
    if not isinstance(fl, dict):
        return
    status = fl.get("status")
    if status != "ok":
        key = "needs_contact_secret" if status == "needs_contact" and not typed_email_possible else status
        line = NOTES_STATUS.get(key, NOTES_STATUS["error"]).format(ticker=plain(fl.get("ticker")) or "this ticker")
        raw = fl.get("errors") if status == "error" else None
        details = ([d for d in (plain(e).rstrip(".") for e in raw if isinstance(e, str)) if d]
                   if isinstance(raw, list) else [])
        if details:                 # what the SEC answered, in the app's own words (a name and a code, never the email)
            line += f" Details: {details[0]}."
        st.caption(esc(line))
        return
    notes = filing_notes(fl)
    if not notes:
        st.caption(esc(filing_notes_quiet(fl)))
        return
    show_html(filing_notes_html(notes, notes_start(fl)))
    links = filing_notes_links(notes)
    if links:
        st.markdown(links)
    st.caption(esc(NOTES_FOOT.format(start=notes_start(fl)) + notes_short_line(fl)))


def load_filing_notes(m, cfg):
    """collect_filings for the strip. None when the filings box is unticked. Never raises: a failure becomes a status."""
    if not cfg.get("ctx_filings", True):
        return None
    try:
        fetches = bool(str(m.get("ticker") or "").strip()) and filings_market(m) == "US" and valid_contact(sec_contact(cfg))
        if fetches:
            with st.spinner("Checking recent SEC filings..."):
                return collect_filings(m, cfg)
        return collect_filings(m, cfg)
    except Exception as exc:  # noqa: BLE001 - the filing notes are an extra: they must never stop the screen
        return {"status": "error", "errors": [type(exc).__name__]}


# ══════════════════════════════════════════════════════════════════════════════
# 8. RENDERERS
# ══════════════════════════════════════════════════════════════════════════════
def render_excluded(m, why):
    s = m["sym"]
    meta = " · ".join(x for x in (m["ticker"], m["sector"], m["industry"]) if x and x != "Unknown")
    show_html(f'<div class="sa-card">{head_html(m["name"], meta)}</div>')
    say("warning", f"**The screen is not applicable to the {m['sector']} sector.** {why}")
    show_html(tiles_html([
        tile_html("Price", fmt_price(m["price"], s)),
        tile_html("Market cap", fmt_big(m["market_cap"], s)),
        tile_html("Trailing P/E", fmt_x(m["pe_ttm"])),
        tile_html("Price / book", fmt_x(m["pb"], 2)),
    ], four=True))
    say("info", "To run the screen anyway (results will be unreliable), turn on the Run anyway box under Settings "
                "(Screen tab) and tap Run audit again.")


def show_reduced(reduced):
    """The notice for reduced-data mode: Yahoo's quote service refused, so the figures were rebuilt from other services."""
    say("warning", "**Reduced-data mode.** Yahoo's quote service is not answering for this symbol, so the figures were "
                   "rebuilt from the annual statements and the price history. This is a rougher screen than usual: some "
                   "figures are annual rather than trailing twelve months, and analyst and insider data are missing. "
                   "Tap Run audit again later for the full version.")
    with st.expander("What was rebuilt, and why"):
        st.markdown("\n".join(f"- {md_plain(n)}" for n in reduced.get("notes") or []))
        st.caption(f"Why: {md_plain(reduced.get('why') or 'not recorded')}")
        if reduced.get("errors"):
            st.caption(f"Also refused or missing: {md_plain('; '.join(reduced['errors']))}")


def render_unverified(m):
    """Reduced-data mode with no sector: the check that keeps banks, insurers and real-estate companies out cannot run."""
    s = m["sym"]
    show_html(f'<div class="sa-card">{head_html(m["name"], m["ticker"])}</div>')
    say("warning", "**The sector could not be confirmed.** Yahoo's quote service is not answering, and its search service "
                   "gave no sector either. The screen keeps banks, insurers and real-estate companies out because its "
                   "rubric does not fit them, and it cannot check that without the sector. Try again in a few minutes. "
                   "To run it anyway (results will be unreliable if the company is a lender or a REIT), turn on the Run "
                   "anyway box under Settings (Screen tab) and tap Run audit again.")
    show_html(tiles_html([tile_html("Price", fmt_price(m["price"], s)), tile_html("Data fetched", m["fetched_at"] or "n/a")]))


def render_public(m, cfg):
    cfg = {**VAL_DEFAULTS, **cfg}       # main() passes the live slider values; a caller that leaves them out gets the defaults
    s = m["sym"]
    pillars = build_public_pillars(m)
    score, coverage, groups = summarize(pillars)
    hard, soft, flags = public_gates(m)
    kind, label, reason = decide(score, coverage, MIN_COVERAGE_PUBLIC, hard, soft)
    try:
        rates = resolve_rates(m, cfg)
    except Exception as exc:  # noqa: BLE001 - an optional feature must never stop the screen
        rates = default_rates(cfg)
        rates["notes"].append(f"The rate links could not be applied ({type(exc).__name__}), so the fixed assumptions are used.")
    fcfg = {**cfg, "req_return": rates["req_return"], "min_pe": rates["min_pe"]}
    fwd, fwd_msg = forward_model(m, fcfg)
    fixed = forward_model(m, cfg)[0] if (rates["r_linked"] or rates["floor_linked"]) else None
    try:
        stress = None if m.get("stress") is None else stress_tests(
            m, m["stress"], (cfg.get("macro") or {}).get("shock", DEFAULT_SHOCK),
            cfg.get("reg_level", REG_LEVELS[0]), cfg.get("reg_note", ""))
    except Exception:  # noqa: BLE001 - same rule: the stress tests are an extra, not part of the screen
        stress = None

    meta = " · ".join(x for x in (m["ticker"], m["sector"], m["industry"]) if x and x != "Unknown")
    foot = (f"Rebuilt without Yahoo's quote service, data fetched {m['fetched_at']}." if m.get("reduced")
            else f"Yahoo Finance data fetched {m['fetched_at']}.")
    show_html(hero_html(m["name"], meta, (fmt_price(m["price"], s), f"Market cap {fmt_big(m['market_cap'], s)}"),
                        kind, label, score, reason, foot))
    if m.get("reduced"):
        show_reduced(m["reduced"])
    rule = sector_rule(m["sector"], m["industry"])
    if rule:
        extra = " You chose to run it anyway, so treat the result as unreliable." if rule[0] == "exclude" else ""
        say("warning", f"**{m['sector']} sector.** {rule[1]}{extra}")
    if m["currency_mismatch"]:
        say("warning", f"The price is in {m['currency']} but financials are reported in {m['fin_currency']}. "
                       "FCF yield and the forward valuation are skipped to avoid mixing currencies.")

    have = sum(1 for p in pillars if p.score is not None)
    if fwd:
        entry = tile_html("Model entry price", fmt_price(fwd["entry"], s), f"Price is {(m['price'] / fwd['entry'] - 1) * 100:+.1f}% vs entry")
    else:
        entry = tile_html("Model entry price", "n/a", "No model value for this stock")
    show_html(tiles_html([tile_html("Data coverage", f"{coverage:.0%}", f"{have} of {len(pillars)} pillars had data"), entry]))
    show_html(group_tiles_html(groups))
    show_findings(hard, soft, flags)
    filings = load_filing_notes(m, cfg)           # None when the filings box is unticked; the Context tab reuses it below
    try:
        show_filing_notes(filings)
    except Exception:  # noqa: BLE001 - an extra above the tabs must never stop the screen
        pass

    flagged = bool(stress) and any(r["status"] == "risk" for r in stress)
    risks = m.get("risks")
    looks = ((risks or {}).get("counts") or {}).get("look", 0)
    show_ctx = bool(cfg.get("show_context"))
    tab_names = ["Scorecard", "Valuation", "Stress tests" + (" ⚠" if flagged else ""),
                 "Hidden risks" + (f" ({looks})" if looks else "")]
    if show_ctx:
        tab_names.append("Context")
    tabs = st.tabs(tab_names + ["Inputs"])
    t1, t2, t3, t5, t4 = tabs[0], tabs[1], tabs[2], tabs[3], tabs[-1]
    with t1:
        show_scorecard(pillars, f"{m['ticker']}_scorecard{'_reduced' if m.get('reduced') else ''}.csv",
                       "Pillar scores (1 = poor, 5 = excellent)")
    with t2:
        show_forward(m, fwd, fwd_msg, fcfg, rates, fixed)
    with t3:
        if stress is None:
            say("info", "The stress tests could not be computed from the data Yahoo returned.")
        else:
            show_stress(stress)
    with t5:
        try:
            show_risks(risks, m)
        except Exception as exc:  # noqa: BLE001 - an optional extra must never stop the screen
            say("info", f"The hidden-risks tab could not be built ({type(exc).__name__}). The screen above is unaffected.")
    if show_ctx:
        with tabs[4]:
            try:
                with st.spinner("Fetching sector and market prices (the first load can be slow; later loads use a cache)..."):
                    ctx = collect_context(m, cfg)
                show_context(ctx, m, filings)
            except Exception as exc:  # noqa: BLE001 - an optional extra must never stop the screen
                say("info", f"The context tab could not be built ({type(exc).__name__}). The screen above is unaffected.")
    with t4:
        st.caption("Check these against the Yahoo Finance page or the company filings before relying on the result.")
        st.dataframe(raw_inputs_table(m), hide_index=True)


def render_venture(vi, fade, cost_ratio, cfg=None, subject=None):
    s = vi["sym"]
    d = venture_derive(vi)
    pillars = build_venture_pillars(vi, d)
    score, coverage, _ = summarize(pillars)
    hard, soft, flags = venture_gates(vi, d)
    kind, label, reason = decide(score, coverage, MIN_COVERAGE_VENTURE, hard, soft)
    can_project = (vi["revenue"] and vi["growth"] is not None and vi["gross_margin"] is not None
                   and vi["burn"] is not None)
    df_proj, summary = project_venture(vi, fade, cost_ratio) if can_project else (None, None)

    src = "Manual inputs." if vi["source"] == "manual" else f"Yahoo Finance data fetched {vi['fetched_at']}."
    meta = "Growth / pre-profit lens" + (f" · {vi['ticker']}" if vi.get("ticker") else "")
    show_html(hero_html(vi["name"], meta, None, kind, label, score, reason, f"{src} Amounts in millions of {s.strip()}."))

    rw, bm = d["runway"], d["burn_multiple"]
    runway = "n/a" if rw is None else "Self-funding" if math.isinf(rw) else f"{rw:.0f} months"
    burn = "n/a" if bm is None else "Self-funding" if bm == 0 else "No net new revenue" if math.isinf(bm) else f"{bm:.2f}x"
    show_html(tiles_html([
        tile_html("Cash runway", runway),
        tile_html("Burn multiple", burn),
        tile_html("Data coverage", f"{coverage:.0%}", "Share of pillar weight that has data"),
    ]))
    show_findings(hard, soft, flags)
    if cfg is not None and subject:                  # a listed company: the same Filing notes strip as a public result
        try:
            show_filing_notes(load_filing_notes(subject, cfg), typed_email_possible="sec_contact" in cfg)
        except Exception:  # noqa: BLE001 - an extra above the tabs must never stop the screen
            pass

    t1, t2, t3 = st.tabs(["Scorecard", "Projection", "Inputs"])
    with t1:
        show_scorecard(pillars, f"{vi['name'].replace(' ', '_')}_venture_scorecard.csv", "Venture pillar scores (1 = poor, 5 = excellent)")
    with t2:
        if df_proj is None:
            say("info", "A projection needs revenue, growth, gross margin and net burn. Fill in the missing inputs.")
        else:
            st.caption("Illustrative operating model, not a forecast. Growth fades each year and the cost base grows "
                       "more slowly than revenue (operating leverage). Change both under Projection assumptions.")
            level, text = breakeven_message(summary)
            say(level, f"**Breakeven.** {text}")
            level, text = funding_message(summary, vi["cash"], s)
            say(level, f"**Funding.** {text}")
            long = df_proj.melt(id_vars="Year", value_vars=["Revenue", "Gross profit", "Cash costs"],
                                var_name="Series", value_name="Amount")
            fig = px.line(long, x="Year", y="Amount", color="Series", markers=True,
                          title="Revenue, gross profit and cash costs (millions)")
            show_chart(style_chart(fig, 320))
            if not df_proj["Cash"].isna().all():
                cash_df = df_proj[["Year", "Cash"]].copy()
                cash_df["Status"] = ["Funded" if v >= 0 else "Shortfall" for v in cash_df["Cash"]]
                fig2 = px.bar(cash_df, x="Year", y="Cash", color="Status",
                              color_discrete_map={"Funded": "#0EA5E9", "Shortfall": "#DC2626"},
                              title="Projected cash balance (millions)")
                show_chart(style_chart(fig2, 280))
                st.caption("A bar below zero means new funding is needed.")
            show = df_proj.copy()
            show["Year"] = ["Today"] + [f"Year {i}" for i in range(1, PROJECTION_YEARS + 1)]
            for col in ("Revenue", "Gross profit", "Cash costs", "Net burn", "Cash"):
                show[col] = show[col].map(lambda v: fmt_mm(None if math.isnan(v) else v, s))
            st.dataframe(show, hide_index=True)
    with t3:
        items = [
            ("Revenue / ARR", fmt_mm(vi["revenue"], s)),
            ("Growth (YoY)", f"{fmt_pct(vi['growth'], 0)}  [{vi.get('growth_src') or 'user input'}]"),
            ("Gross margin", fmt_pct(vi["gross_margin"])),
            ("Net revenue retention", fmt_pct(vi["nrr"], 0)),
            ("TAM", vi["tam"] or "n/a"),
            ("Cash on hand", fmt_mm(vi["cash"], s)),
            ("Debt", fmt_mm(vi.get("debt"), s)),
            ("Annual net burn (negative = cash-generative)", fmt_mm(vi["burn"], s)),
            ("Net new revenue, last 12 months (derived)", fmt_mm(d["net_new"], s)),
            ("Rule of 40: growth + free-cash-flow margin (derived)", "n/a" if d["rule40"] is None else f"{d['rule40']:.0f}"),
        ]
        st.dataframe(pd.DataFrame(items, columns=["Input", "Value"]), hide_index=True)
        if vi["source"] == "ticker":
            st.caption("Growth is the latest-quarter year-on-year rate and burn is free cash flow, both from Yahoo. "
                       "Neither is ARR or operating burn, so treat the burn multiple as an approximation.")


# ══════════════════════════════════════════════════════════════════════════════
# 9. APP FLOW
# ══════════════════════════════════════════════════════════════════════════════
def explain_error(exc):
    text = f"{type(exc).__name__}: {exc}"
    if any(k in text for k in ("RateLimit", "Too Many Requests", "429")):
        return ("Yahoo Finance is rate-limiting this server, which is common on shared cloud hosts. "
                "Wait a minute and tap Run audit again. Data that was fetched successfully is cached for an hour.")
    return f"The analysis could not be completed. {text}"


def macro_inputs():
    """Inputs shared by the rate links, the stress tests and the macro panel. The boxes show percent; the
    returned dict holds fractions (None = left blank)."""
    frac = lambda v: None if v is None else v / 100
    mc = {
        "erp": st.slider("Equity risk premium (%)", 3.0, 8.0, round(DEFAULT_ERP * 100, 2), 0.25, key="m_erp",
                         help="Added to the 10-year yield to get the required return. Published estimates run about 4% to 6%.") / 100,
        "g_us": st.slider("Long-run growth for the floor, US-dollar stocks (%)", 1.0, 5.0, round(DEFAULT_G_US * 100, 2), 0.25,
                          key="m_gus", help="Used only when the exit-multiple floor is rate-linked. Roughly long-run nominal growth.") / 100,
        "g_in": st.slider("Long-run growth for the floor, Indian stocks (%)", 2.0, 8.0, round(DEFAULT_G_IN * 100, 2), 0.25,
                          key="m_gin", help="Higher than the US figure because Indian inflation and nominal growth are higher.") / 100,
        "shock": st.slider("Rate rise for the stress test (percentage points)", 0.5, 4.0, round(DEFAULT_SHOCK * 100, 2), 0.5,
                           key="m_shock", help="Used by the interest-cover stress test.") / 100,
    }
    st.markdown("**Typed-in figures** (leave blank where not needed)")
    mc["us_y10"] = frac(st.number_input(
        "US 10-year yield override (%)", min_value=0.1, max_value=25.0, value=None, step=0.05, format="%.2f", key="m_us10",
        placeholder="blank = use live data", help="Overrides the live yield, for example if the live fetch fails."))
    mc["in_y10"] = frac(st.number_input(
        "India 10-year government bond yield (%)", min_value=0.1, max_value=25.0, value=None, step=0.05, format="%.2f",
        key="m_in10", placeholder="not set", help="Needed for the rate links on Indian stocks. Check the latest figure."))
    mc["in_repo"] = frac(st.number_input(
        "India repo rate (%)", min_value=0.0, max_value=25.0, value=None, step=0.05, format="%.2f", key="m_repo",
        placeholder="not set", help="Shown in the macro backdrop only."))
    mc["in_cpi"] = frac(st.number_input(
        "India CPI inflation, latest year on year (%)", min_value=-5.0, max_value=30.0, value=None, step=0.1, format="%.1f",
        key="m_incpi", placeholder="not set", help="Shown in the macro backdrop only."))
    return mc


# ══════════════════════════════════════════════════════════════════════════════
# 9b. COMPANY SEARCH  (version 2.3: type a company name as well as a ticker symbol)
# ══════════════════════════════════════════════════════════════════════════════
SEARCH_TTL = 60 * 60           # seconds a company search stays cached
SEARCH_FETCH = 12              # matches asked of Yahoo. Listings on other exchanges are dropped afterwards, so ask for extra
SEARCH_MAX_OPTIONS = 8         # most companies offered in the pick-one list
SEARCH_TIMEOUT = 10            # seconds to wait for Yahoo's search
QUERY_MAX_CHARS = 60           # longest text sent to the search
SYMBOL_MAX_CHARS = 24
SYMBOL_RE = re.compile(r"\^?[A-Za-z0-9&=\-]+(?:\.[A-Za-z0-9]{1,4})?")    # AAPL, BRK-B, M&M.NS, 500325.BO
SYMBOL_HINT = "US: AAPL. India NSE: RELIANCE.NS. India BSE: 500325.BO."
KIND_TEXT = {                  # Yahoo quote types that are not company stocks
    "ETF": "an ETF", "MUTUALFUND": "a mutual fund", "INDEX": "an index", "CURRENCY": "a currency pair",
    "CRYPTOCURRENCY": "a cryptocurrency", "FUTURE": "a futures contract", "OPTION": "an options contract",
    "MONEYMARKET": "a money-market fund",
}
LOOKUP_PENDING, LOOKUP_NOTICE, LOOKUP_NOTE = "lookup_pending", "lookup_notice", "lookup_note"   # session-state keys


class SearchError(Exception):
    """Yahoo's company search could not be used. The message is safe to show."""


def clean_query(text):
    """Typed text -> one line with no control characters, at most QUERY_MAX_CHARS long."""
    if not isinstance(text, str):
        return ""
    text = "".join(ch if ch.isprintable() else " " for ch in text)
    return " ".join(text.split())[:QUERY_MAX_CHARS].strip()


def is_symbol(text):
    """True for text shaped like a Yahoo ticker: one word of letters, digits and a few signs, with at most one exchange
    ending (AAPL, BRK-B, M&M.NS, 500325.BO)."""
    return (isinstance(text, str) and len(text) <= SYMBOL_MAX_CHARS and SYMBOL_RE.fullmatch(text) is not None
            and any(ch.isalnum() for ch in text))


def md_plain(text):
    """Text that came from outside the app, made safe to show as markdown: no emphasis, links or LaTeX."""
    return re.sub(r"([\\`*_\[\]~$])", r"\\\1", str(text))


def first_word(text):
    """First word of a name, lower-cased. It tells 'Ford Motor Company' from 'Forward Industries'."""
    found = re.match(r"[^\W_]+", str(text).casefold())
    return found.group(0) if found else ""


def listing_scope(symbol):
    """US (no ending), IN (NSE or BSE) or other. Yahoo marks every listing outside the US with an ending after a dot and
    writes US share classes with a dash (BRK-B)."""
    if symbol.endswith((".NS", ".BO")):
        return "IN"
    return "other" if "." in symbol else "US"


def kind_text(kind):
    if kind in KIND_TEXT:
        return KIND_TEXT[kind]
    return f"not a company stock (Yahoo type: {kind.lower()})" if kind else "not a company stock"


def _text(value, limit=80):
    """A short one-line string, or '' when the value is not text."""
    if not isinstance(value, str):
        return ""
    return " ".join("".join(ch if ch.isprintable() else " " for ch in value).split())[:limit]


def candidate_from_quote(quote):
    """One quote from Yahoo's search -> a plain dict, or None when it cannot be used. Nothing from outside is trusted:
    the symbol must look like a symbol, and every other field is cut to a short plain string."""
    if not isinstance(quote, dict) or not isinstance(quote.get("symbol"), str):
        return None
    symbol = quote["symbol"].strip().upper()
    if not is_symbol(symbol):
        return None
    kind = _text(quote.get("quoteType"), 20).upper() or _text(quote.get("typeDisp"), 20).upper()
    return {
        "symbol": symbol,
        "name": _text(quote.get("longname")) or _text(quote.get("shortname")) or symbol,
        "exchange": _text(quote.get("exchDisp"), 30) or _text(quote.get("exchange"), 12),
        "industry": _text(quote.get("industry"), 40) or _text(quote.get("industryDisp"), 40),
        "kind": kind,
        "is_equity": kind in ("", "EQUITY"),      # an answer with no type at all is given the benefit of the doubt
        "scope": listing_scope(symbol),
        "base": symbol.split(".")[0],
    }


def _search_kwargs(cls):
    """The options of yfinance's Search that the installed version understands (older versions have fewer)."""
    wanted = {"max_results": SEARCH_FETCH, "news_count": 0, "lists_count": 0, "timeout": SEARCH_TIMEOUT}
    try:
        params = inspect.signature(cls).parameters
    except (TypeError, ValueError):
        return {"max_results": SEARCH_FETCH}
    if any(p.kind is p.VAR_KEYWORD for p in params.values()):
        return wanted
    return {k: v for k, v in wanted.items() if k in params}


def _search_quotes(query):
    """The raw quotes of Yahoo's search for some text. Raises SearchError when Yahoo cannot be asked or answers with
    something unusable."""
    cls = getattr(yf, "Search", None)
    if cls is None:
        raise SearchError("This version of yfinance has no company search (it needs 0.2.54 or newer).")
    try:
        found = cls(query, **_search_kwargs(cls))
        if not getattr(found, "response", None) and callable(getattr(found, "search", None)):
            ran = found.search()                 # some versions search when built, others only when asked
            found = ran if hasattr(ran, "quotes") else found
        quotes = found.quotes
    except Exception as exc:  # noqa: BLE001 - any network or format problem becomes one plain message
        raise SearchError(f"Yahoo's company search did not answer ({type(exc).__name__}).") from None
    if not isinstance(quotes, (list, tuple)):
        raise SearchError("Yahoo's company search answered in a form this app does not understand.")
    return quotes


@st.cache_data(ttl=SEARCH_TTL, max_entries=64, show_spinner=False)
def search_companies(query: str) -> list:
    """Yahoo's search for a company name or ticker -> candidate dicts, closest first. Raises SearchError when Yahoo
    cannot be asked or answers with something unusable, so a failure is never cached."""
    out, seen = [], set()
    for quote in _search_quotes(query):
        cand = candidate_from_quote(quote)
        if cand and cand["symbol"] not in seen:
            seen.add(cand["symbol"])
            out.append(cand)
    return out


def canonical_sector(text):
    """Yahoo's own spelling of a sector name for text that differs from it only in capital letters, hyphens, underscores or
    spacing, else ''. A sector this does not recognise counts as missing, so the bank and real-estate check never works from
    a name it could not read."""
    key = " ".join(re.sub(r"[_\-]+", " ", str(text)).split()).casefold()
    return next((name for name in YAHOO_SECTORS if name.casefold() == key), "")


@st.cache_data(ttl=SEARCH_TTL, max_entries=64, show_spinner=False)
def fetch_quote_meta(symbol: str) -> dict:
    """Name, sector and industry of one symbol from Yahoo's search service, which is a different service from the quote
    one and can still answer when that one refuses. Raises SearchError when the search does not list the symbol, so a
    miss is never cached."""
    want = str(symbol).strip().upper()
    for quote in _search_quotes(want):
        if isinstance(quote, dict) and str(quote.get("symbol") or "").strip().upper() == want:
            return {"name": _text(quote.get("longname")) or _text(quote.get("shortname")),
                    "sector": canonical_sector(_text(quote.get("sector"), 40)) or canonical_sector(_text(quote.get("sectorDisp"), 40)),
                    "industry": _text(quote.get("industry"), 40) or _text(quote.get("industryDisp"), 40)}
    raise SearchError(f"Yahoo's search does not list {want}.")


def _run(symbol, note=None):
    return {"action": "run", "symbol": symbol, "note": note}


def _choose(options, notes):
    return {"action": "choose", "options": options[:SEARCH_MAX_OPTIONS],
            "more": max(0, len(options) - SEARCH_MAX_OPTIONS), "notes": list(notes)}


def _stop(kind, text):
    return {"action": "stop", "kind": kind, "text": text}


def decide_target(query, search=None):
    """What a click on Run audit should do with the typed text. Returns one of
         {"action": "run", "symbol", "note"}                analyse this symbol now
         {"action": "choose", "options", "more", "notes"}   ask which company is meant
         {"action": "stop", "kind", "text"}                 nothing to run: show the message
    A symbol with an exchange ending (TCS.NS, 7203.T) names one listing, so it is used as typed with no search. Anything
    else is looked up on Yahoo. A clear ticker runs straight away. A name that fits exactly one US or Indian company
    runs with a note saying what it matched. Anything that could mean more than one company asks. If the lookup fails, a
    symbol-shaped text is used as typed, exactly as version 2.2 did."""
    q = clean_query(query)
    if not q:
        return _stop("error", "Type a company name or a ticker symbol in the search box, then tap Run audit.")
    token, symbol_like = q.upper(), is_symbol(q)
    if symbol_like and "." in q:
        return _run(token)
    try:
        found = (search or search_companies)(q)
        if not isinstance(found, list):
            raise SearchError("Yahoo's company search answered in a form this app does not understand.")
    except Exception as exc:  # noqa: BLE001 - whatever went wrong, the typed text still gets its chance
        why = str(exc) if isinstance(exc, SearchError) else "Yahoo's company search did not answer."
        if symbol_like:
            return _run(token, f"{why} So '{q}' was used as a ticker symbol. If it fails, type the company's ticker symbol.")
        return _stop("warning", f"{why} Without it a company name cannot be looked up. Type the ticker symbol instead "
                                f"({SYMBOL_HINT}), or try again in a minute.")
    equities = [c for c in found if c["is_equity"]]
    local = [c for c in equities if c["scope"] != "other"]          # US or Indian listings
    exact = next((c for c in found if c["symbol"] == token), None) if symbol_like else None
    notes = []
    if exact is not None and not exact["is_equity"]:
        notes.append(f"{exact['symbol']} ({exact['name']}) is {kind_text(exact['kind'])}, which this screen does not cover.")
        exact = None
    if exact is not None:
        # The text is a ticker. Ask only if it could also mean something else: the same ticker on the NSE or BSE
        # (TCS and TCS.NS), or a company whose name begins with it (ford: FORD is Forward Industries, F is Ford Motor).
        word, own = q.casefold(), first_word(exact["name"])
        rivals = [c for c in local if c["symbol"] != exact["symbol"]
                  and (c["base"] == token or (first_word(c["name"]) == word and own != word))]
        if not rivals:
            return _run(exact["symbol"])
        keep = {exact["symbol"]} | {c["symbol"] for c in rivals}
        return _choose([c for c in found if c["symbol"] in keep], notes)
    pool = local or equities
    if not pool:
        if notes:
            return _stop("warning", f"{notes[0]} This screen works on individual companies: type a company name or a "
                                    "stock's ticker symbol.")
        if found:
            other = found[0]
            return _stop("warning", f"'{q}' matches {other['name']} ({other['symbol']}), which is {kind_text(other['kind'])}, "
                                    "not a company. This screen works on individual companies: type a company name or a "
                                    "stock's ticker symbol.")
        if symbol_like:
            return _run(token)                  # Yahoo has never heard of it: let the data fetch say so, as before
        return _stop("warning", f"No listed company matched '{q}'. Check the spelling, try the full company name, or type "
                                f"the ticker symbol ({SYMBOL_HINT}).")
    hidden = len(equities) - len(local) if local else 0
    if hidden:
        notes.append(f"{hidden} listing{'s' if hidden != 1 else ''} on exchanges outside the US and India "
                     f"{'was' if hidden == 1 else 'were'} left out. To analyse one, type its ticker with the exchange "
                     "ending, for example 7203.T.")
    if not local:
        notes.append("These all trade outside the US and India. This screen is built for those two markets, so some "
                     "checks may not fit.")
        return _choose(pool, notes)
    if len(pool) == 1:
        cand = pool[0]
        where = f", {cand['exchange']}" if cand["exchange"] else ""
        return _run(cand["symbol"], " ".join([f"Searched for '{q}' and found {cand['name']} ({cand['symbol']}{where})."] + notes))
    return _choose(pool, notes)


def option_label(cand):
    parts = [cand["name"], cand["symbol"]] + [x for x in (cand["exchange"], cand["industry"]) if x]
    return md_plain(" · ".join(parts))


def needs_lookup(cfg):
    """Only the modes that take a company from the search box need its name settled."""
    return cfg.get("mode") == MODE_PUBLIC or (cfg.get("mode") == MODE_VENTURE and cfg.get("source") == SRC_TICKER)


def begin_run(cfg):
    """A click on the run button: settle which company is meant, then start the run, ask, or explain."""
    ss = st.session_state
    relock()                # a new run starts with the sliders locked
    for key in (LOOKUP_PENDING, LOOKUP_NOTICE, LOOKUP_NOTE):
        ss.pop(key, None)
    if not needs_lookup(cfg):
        ss["active_cfg"] = cfg
        return
    query = cfg.get("query") or ""
    with st.spinner(f"Looking up {md_plain(query)}..." if query else "Checking the search box..."):
        verdict = decide_target(query)
    if verdict["action"] == "run":
        ss["active_cfg"] = {**cfg, "ticker": verdict["symbol"]}
        if verdict.get("note"):
            ss[LOOKUP_NOTE] = verdict["note"]
        return
    ss.pop("active_cfg", None)
    if verdict["action"] == "choose":
        ss[LOOKUP_PENDING] = {"query": query, "cfg": cfg, "options": verdict["options"], "more": verdict["more"],
                              "notes": verdict["notes"]}
    else:
        ss[LOOKUP_NOTICE] = (verdict["kind"], verdict["text"])


def choose_option(symbol):
    """Button callback: run the company that was picked, with the settings in force when Run audit was clicked."""
    ss = st.session_state
    pending = ss.get(LOOKUP_PENDING)
    if not pending or symbol not in {c["symbol"] for c in pending["options"]}:
        return
    relock()
    for key in (LOOKUP_PENDING, LOOKUP_NOTICE, LOOKUP_NOTE):
        ss.pop(key, None)
    ss["active_cfg"] = {**pending["cfg"], "ticker": symbol}


def show_lookup():
    """The pick-one list, or the message left by the last click on the run button. True if anything was shown."""
    ss = st.session_state
    pending, notice = ss.get(LOOKUP_PENDING), ss.get(LOOKUP_NOTICE)
    if pending:
        st.subheader("Which company do you mean?")
        st.caption(md_plain(f"'{pending['query']}' matches more than one listed company. Tap the one you want and the "
                            "audit starts straight away."))
        for i, cand in enumerate(pending["options"]):
            st.button(option_label(cand), key=f"lookup_pick_{i}", on_click=choose_option, args=(cand["symbol"],))
        if pending["more"]:
            st.caption(f"{pending['more']} more matches are not shown. Type more of the name to narrow the list.")
        for note in pending["notes"]:
            st.caption(md_plain(note))
    if notice:
        getattr(st, notice[0])(md_plain(notice[1]))
    return bool(pending or notice)


def same_settings(active, cfg):
    """True while the controls still hold the settings the results were made with. The symbol a run resolved to is left
    out (typing 'apple' resolves to AAPL), and the typed text is compared without regard to case."""
    def view(d):
        rest = {k: v for k, v in d.items() if k not in ("ticker", "query")}
        rest["query"] = str(d.get("query", "")).casefold()
        return rest
    return view(active) == view(cfg)


RUN_LABEL, MACRO_LABEL = "Run audit", "Load backdrop"
MODE_LABELS = {MODE_PUBLIC: "Stocks", MODE_VENTURE: "Pre-profit", MODE_MACRO: "Macro"}
MODE_HELP = {
    MODE_PUBLIC: "15-pillar quality screen for profitable listed companies in the US and India.",
    MODE_VENTURE: "Venture lens for loss-making or early-stage companies: a listed ticker, or your own startup numbers.",
    MODE_MACRO: "US and India rates, inflation and market readings side by side.",
}
MODE_KEY, MODE_LAST = "mode_pick", "mode_last"      # session-state keys: the switch's own value, and the last mode that was chosen


def restore_mode():
    """Callback for the mode switch. Tapping the chosen segment again clears it, so the last mode is put back and one
    mode is always selected."""
    ss = st.session_state
    if ss.get(MODE_KEY) not in MODE_LABELS:
        ss[MODE_KEY] = ss.get(MODE_LAST, MODE_PUBLIC)


def pick_mode():
    """The three-way mode switch at the top of the page. It is a segmented control where Streamlit has one, and a
    horizontal radio on older versions."""
    ss = st.session_state
    modes = list(MODE_LABELS)
    ss.setdefault(MODE_KEY, MODE_PUBLIC)
    if hasattr(st, "segmented_control"):
        options = dict(format_func=MODE_LABELS.get, key=MODE_KEY, on_change=restore_mode, label_visibility="collapsed")
        try:
            # Full width, so that all three labels fit (by default the control is only as wide as its content)
            picked = st.segmented_control("Evaluation mode", modes, width="stretch", **options)
        except Exception:       # noqa: BLE001 - a Streamlit whose segmented control has no width option, or not this value
            picked = st.segmented_control("Evaluation mode", modes, **options)
    else:
        picked = st.radio("Evaluation mode", modes, format_func=MODE_LABELS.get, key=MODE_KEY, horizontal=True,
                          label_visibility="collapsed")
    mode = picked if picked in MODE_LABELS else ss.get(MODE_LAST, MODE_PUBLIC)
    ss[MODE_LAST] = mode
    return mode


def controls():
    """Everything the old sidebar held, on the page itself: the mode switch, the search box with its Run button (a form,
    so the Go key on the phone keyboard runs it), and the optional settings folded away. Returns (cfg, clicked)."""
    mode = pick_mode()
    cfg = {"mode": mode}
    st.caption(MODE_HELP[mode])
    clicked = False
    if mode == MODE_PUBLIC:
        with st.form("run_public"):
            cfg["query"] = clean_query(st.text_input(
                "Company name or ticker", value="NVDA", placeholder="Apple, AAPL, Tata Motors, RELIANCE.NS",
                help=f"Type a company name or a ticker symbol. {SYMBOL_HINT} If a name could mean more than one company, "
                     "you will be asked which one."))
            clicked = st.form_submit_button(RUN_LABEL, type="primary")
        cfg["ticker"] = cfg["query"].upper()
        # Settings sit outside the form, because the per-ticker widgets below take their keys from the typed text.
        with st.expander("Settings"):
            cfg["sec_contact"] = st.text_input(
                "Contact email for the SEC (needed for filings)", value="", max_chars=100, key="sec_contact",
                help="The SEC asks every automated request to carry a contact email. It is sent to the SEC with each "
                     "request and nowhere else, and is kept only for your current session. It turns on the Filing notes "
                     "strip and the filings list for US companies. You can also set SEC_CONTACT in the app's secrets, "
                     "which keeps it for good.").strip()
            t_screen, t_value, t_macro, t_context = st.tabs(["Screen", "Valuation", "Macro", "Context"])
            with t_screen:
                cfg["loss_handling"] = st.selectbox(
                    "If trailing net income is zero or negative", LOSS_OPTIONS,
                    help=f"Auto sends loss-makers with revenue growth of {ROUTE_GROWTH_MIN:.0%} or more to the venture lens. "
                         "Other loss-makers stay in the screen, where a hard gate caps them at Weak.")
                cfg["allow_excluded"] = st.checkbox(
                    "Run anyway for banks, insurers and REITs", value=False,
                    help="The rubric does not fit these sectors. Results will be unreliable.")
            with t_value:
                st.caption("The six valuation sliders (margin of safety, required return, growth basis, maximum growth, "
                           "target PEG and maximum exit P/E) moved. Run a company, open its Valuation tab, and they sit "
                           "right above the numbers they change.")
            with t_macro:
                st.caption("Optional. Everything here is off by default. With both boxes unticked, scores and the forward "
                           "valuation are exactly as before.")
                cfg["link_r"] = st.checkbox(
                    "Tie the required return to the 10-year yield", value=False, key="link_r",
                    help="Required return = 10-year government yield + equity risk premium. US-dollar stocks use the US yield "
                         "(live, or typed in below); Indian stocks use the India yield typed in below. The Required annual "
                         "return slider in the Valuation tab of the result is the fallback when no yield is available.")
                cfg["link_floor"] = st.checkbox(
                    "Tie the exit-multiple floor to rates", value=False, key="link_floor",
                    help=f"Replaces the fixed {MIN_PE:.0f}x floor with 1 / (required return - long-run growth), kept between "
                         f"{FLOOR_PE_MIN:.0f}x and {FLOOR_PE_MAX:.0f}x.")
                cfg["macro"] = macro_inputs()
                cfg["reg_level"] = st.selectbox(
                    "Regulatory or policy exposure (your view)", REG_LEVELS, key=f"reg_level_{cfg['ticker']}",
                    help="Shown in the stress tests for this ticker. Never scored.")
                cfg["reg_note"] = st.text_input("Regulation note (optional)", value="", max_chars=140,
                                                key=f"reg_note_{cfg['ticker']}")
            with t_context:
                st.caption("Optional. Off by default. Adds a tab with the stock's sector against the market, trend health, how "
                           "the sector held up in past sell-offs, an all-sector leaderboard, headlines and a research "
                           "checklist. Information only: the rating never changes. The Filing notes strip near the top "
                           "of a US result is separate from this tab: it follows the SEC filings box below and the contact email box at the "
                           "top of Settings.")
                cfg["show_context"] = st.checkbox(
                    "Show the sector & market context tab", value=False, key="show_ctx",
                    help="Fetches price history for the stock, its sector and the market from Yahoo Finance when you tap Run audit.")
                cfg["ctx_board"] = st.checkbox(
                    "Include the all-sector leaderboard", value=True, key="ctx_board",
                    help="Ranks every sector by recent performance. Fetches about ten more price series on the first run "
                         "(then cached for three hours); untick it if Yahoo is rate-limiting you.")
                cfg["ctx_proxy"] = st.text_input(
                    "Compare with this fund or index (optional)", value="", max_chars=20, key=f"ctx_proxy_{cfg['ticker']}",
                    help="Blank = chosen from Yahoo's sector (US: the Select Sector SPDR funds; India: NSE sector indexes). "
                         "For a narrower theme type a Yahoo symbol, for example XRT (US retail) or SMH (semiconductors).",
                ).strip().upper()
                cfg["ctx_date"] = st.text_input(
                    "Catalyst date (optional, YYYY-MM-DD)", value="", max_chars=10, key=f"ctx_date_{cfg['ticker']}",
                    help="If the stock moved on news, enter the date to see how far the stock, its sector and the market have "
                         "moved since then, and how much of the move is still held. It also starts the filings list from "
                         "that date.").strip()
                cfg["ctx_alloc"] = st.checkbox(
                    "Include capital-allocation numbers", value=True, key="ctx_alloc",
                    help="Asset growth, capital spending against depreciation, cash paid for acquisitions, goodwill, debt "
                         "and share-count changes, worked out from the annual statements the app has already loaded. "
                         "No extra fetching.")
                cfg["ctx_filings"] = st.checkbox(
                    "Include recent SEC filings (US companies)", value=True, key="ctx_filings",
                    help="Lists the company's recent 8-K reports (agreements, completed acquisitions, equity sales, officer "
                         "changes and so on) from SEC EDGAR in the Context tab, and puts a short Filing notes strip near the "
                         "top of a US result when the filings include a restatement notice, an auditor change, an impairment, "
                         "a listing notice, a default or a recent officer or director change. The strip does not need the "
                         "Context tab. Nothing is fetched until you give a contact email in the box at the top of Settings.")
    elif mode == MODE_MACRO:
        with st.expander("Assumptions and typed-in figures", expanded=True):
            st.caption("US data loads automatically. For India, type the bond yield, policy rate and inflation in below.")
            cfg["macro"] = macro_inputs()
        clicked = st.button(MACRO_LABEL, type="primary")
    else:
        cfg["source"] = st.radio("Data source", [SRC_MANUAL, SRC_TICKER], horizontal=True)
        if cfg["source"] == SRC_TICKER:
            with st.form("run_venture_ticker"):
                cfg["query"] = clean_query(st.text_input(
                    "Company name or ticker (loss-making or growth company)", value="CRWV",
                    placeholder="CoreWeave, CRWV",
                    help=f"Type a company name or a ticker symbol. {SYMBOL_HINT} If a name could mean more than one "
                         "company, you will be asked which one."))
                cfg["nrr"] = st.number_input("Net revenue retention % (0 = unknown)", 0, 200, 0, 5)
                cfg["tam"] = st.selectbox("TAM (your judgement, annual USD-equivalent)", TAM_CHOICES,
                                          index=len(TAM_CHOICES) - 1)
                clicked = st.form_submit_button(RUN_LABEL, type="primary")
            cfg["ticker"] = cfg["query"].upper()
        else:
            with st.form("run_venture_manual"):
                cfg["name"] = st.text_input("Company name", value="My SaaS Venture").strip()
                cfg["sym"] = st.selectbox("Currency symbol", ["$", "₹", "€", "£"])
                cfg["arr"] = st.number_input("Current ARR / revenue (millions)", min_value=0.1, value=10.0, step=1.0)
                cfg["growth"] = st.slider("YoY growth (%)", -20, 400, 85, 5)
                cfg["gm"] = st.slider("Gross margin (%)", 10, 95, 75, 5)
                cfg["nrr"] = st.slider("Net revenue retention (%)", 70, 160, 115, 5)
                cfg["tam"] = st.selectbox("TAM (annual USD-equivalent)", TAM_CHOICES, index=0)
                cfg["cash"] = st.number_input("Cash on hand (millions)", min_value=0.0, value=12.0, step=1.0)
                cfg["burn"] = st.number_input("Annual net burn (millions; negative = cash-generative)", value=6.0, step=1.0)
                clicked = st.form_submit_button(RUN_LABEL, type="primary")
        with st.expander("Projection assumptions"):
            cfg["fade"] = st.slider("Growth fade per year", 0.5, 1.0, DEFAULT_FADE, 0.05,
                                    help="Growth in year t = starting growth x fade^t.")
            cfg["cost_ratio"] = st.slider("Cost growth as a share of revenue growth", 0.2, 1.0, DEFAULT_COST_RATIO, 0.05,
                                          help="Lower means more operating leverage.")
    return cfg, clicked


def load(ticker):
    if not ticker:
        raise DataError("Type a company name or a ticker symbol in the search box, then tap Run audit.")
    with st.spinner(f"Fetching Yahoo Finance data for {ticker}..."):
        return fetch_snapshot(ticker)


def run_public(cfg):
    snap = load(cfg["ticker"])
    m = extract_public_metrics(snap)
    try:
        m["stress"] = stress_inputs(snap, m)
    except Exception:  # noqa: BLE001 - the stress tests are an optional extra: never let them stop the screen
        m["stress"] = None
    try:
        m["risks"] = hidden_risks(snap, m)
    except Exception:  # noqa: BLE001 - the hidden-risk checks are an optional extra too: never let them stop the screen
        m["risks"] = None
    try:
        m["lb_src"] = lookback_source(snap, m)
    except Exception as exc:  # noqa: BLE001 - the look-back is an optional extra: never let it stop the screen
        m["lb_src"], m["lb_facts"] = None, {"error": type(exc).__name__}
    if not m["lb_src"] and "lb_facts" not in m:
        try:
            m["lb_facts"] = lookback_facts(snap, m)
        except Exception as exc:  # noqa: BLE001 - what Yahoo sent is only for the sentence that explains an empty look-back
            m["lb_facts"] = {"error": type(exc).__name__}
    if cfg.get("show_context"):
        try:
            m["ctx_info"] = ctx_info(snap)
        except Exception:  # noqa: BLE001 - same rule for the context tab
            m["ctx_info"] = None
        if cfg.get("ctx_alloc", True):
            try:
                m["ctx_alloc"] = capital_allocation(snap)
            except Exception:  # noqa: BLE001 - same rule again
                m["ctx_alloc"] = {"dates": [], "values": {}, "acq3": None, "glance": [],
                                  "notes": ["The capital-allocation figures could not be worked out from the data Yahoo "
                                            "returned."]}
    rule = sector_rule(m["sector"], m["industry"])
    if rule and rule[0] == "exclude" and not cfg["allow_excluded"]:
        render_excluded(m, rule[1])
        return
    if m.get("reduced") and m["sector"] == "Unknown" and not cfg["allow_excluded"]:
        render_unverified(m)       # without a sector the bank / insurer / REIT rule cannot run, so no rating is issued
        return
    if m["ni_ttm"] is not None and m["ni_ttm"] <= 0:
        growth = coalesce(m["rev_growth_yoy"], m["rev_cagr"])
        choice = cfg["loss_handling"]
        if choice == LOSS_VENTURE:
            why = "your Settings say to always use the venture lens"
            to_venture = True
        elif choice == LOSS_AUTO and growth is not None and growth >= ROUTE_GROWTH_MIN:
            why = f"revenue is growing {growth * 100:.0f}%"
            to_venture = True
        else:
            to_venture = False
        if to_venture:
            say("warning", f"**Routed to the venture lens.** {m['name']} has negative trailing net income and {why}, "
                           "so profit-based metrics do not apply. Switch to the Pre-profit mode at the top to add NRR, "
                           "TAM or change the projection assumptions.")
            if m.get("reduced"):
                show_reduced(m["reduced"])
            render_venture(venture_inputs_from_snapshot(snap), DEFAULT_FADE, DEFAULT_COST_RATIO, cfg, subject=m)
            return
        if choice == LOSS_SCREEN:
            say("warning", "**Trailing net income is negative.** Your Settings say to always run the quality screen, "
                           "so the loss-making gate caps the result at Weak.")
        else:
            say("warning", "**Trailing net income is negative and growth is below the venture-routing threshold "
                           f"({ROUTE_GROWTH_MIN:.0%}).** The quality screen runs anyway, and the loss-making gate "
                           "caps the result at Weak.")
    render_public(m, cfg)


def run_venture(cfg):
    if cfg["source"] == SRC_TICKER:
        snap = load(cfg["ticker"])
        if snap.get("reduced"):
            show_reduced(snap["reduced"])
        vi = venture_inputs_from_snapshot(
            snap,
            nrr=cfg["nrr"] / 100 if cfg["nrr"] else None,
            tam=None if cfg["tam"] == TAM_UNKNOWN else cfg["tam"],
        )
        subject = {"ticker": snap["ticker"], "currency": (snap.get("info") or {}).get("currency"), "reduced": snap.get("reduced")}
    else:
        subject = None
        vi = {
            "name": cfg["name"] or "Startup", "ticker": None, "sym": cfg["sym"], "source": "manual",
            "fetched_at": None, "revenue": cfg["arr"], "growth": cfg["growth"] / 100,
            "growth_src": "User input", "gross_margin": cfg["gm"] / 100, "nrr": cfg["nrr"] / 100,
            "tam": None if cfg["tam"] == TAM_UNKNOWN else cfg["tam"],
            "cash": cfg["cash"], "debt": None, "burn": cfg["burn"],
        }
    render_venture(vi, cfg["fade"], cfg["cost_ratio"], cfg, subject=subject)


def run_macro(cfg):
    mc = cfg["macro"]
    with st.spinner("Fetching US and India market data (the first load can take about ten seconds)..."):
        data = collect_macro(mc)
    show_macro_panel(data, mc)


def main():
    show_html(f"{style_html(host_theme())}{brand_html()}")
    seed_valuation()        # the valuation sliders live in the result's Valuation tab; their values are read from here
    cfg, clicked = controls()
    if clicked:
        begin_run(cfg)
    asked = show_lookup()
    active = st.session_state.get("active_cfg")
    if active and active.get("mode") != cfg["mode"]:
        active = None       # a result from another mode stays stored, but is not shown under this mode's controls

    if not active:
        if not asked:
            show_html(empty_html(cfg["mode"]))
    else:
        if not same_settings(active, cfg):
            st.caption("Settings changed since the last run. Tap "
                       f"{MACRO_LABEL if cfg['mode'] == MODE_MACRO else RUN_LABEL} again to refresh the results.")
        if st.session_state.get(LOOKUP_NOTE):
            st.caption(md_plain(st.session_state[LOOKUP_NOTE]))
        try:
            if active["mode"] == MODE_PUBLIC:
                run_public({**active, **valuation_values()})        # the sliders act at once: no second tap on Run audit
            elif active["mode"] == MODE_MACRO:
                run_macro(active)
            else:
                run_venture(active)
        except YahooUnavailable as exc:
            say("error", str(exc))
            with st.expander("Technical details"):
                st.markdown("\n".join(f"- {md_plain(line)}" for line in exc.details) or "Nothing more was recorded.")
        except DataError as exc:
            say("error", str(exc))
        except Exception as exc:  # noqa: BLE001 - show any data or network problem instead of a blank page
            say("error", explain_error(exc))
            with st.expander("Technical details"):
                st.exception(exc)

    st.divider()
    with st.expander("Methodology and limits"):
        st.markdown(
            "- **Scoring:** each pillar scores 1 to 5 against fixed thresholds. The composite is the weighted average "
            "of pillars that have data; missing pillars are left out and the remaining weights are rescaled.\n"
            f"- **Coverage rule:** a result needs at least {MIN_COVERAGE_PUBLIC:.0%} of pillar weight to have data "
            f"({MIN_COVERAGE_VENTURE:.0%} in the venture lens).\n"
            f"- **Result bands:** Strong at {STRONG_MIN} or more, Mixed from {MIXED_MIN}, Weak below. "
            "A hard safety gate forces Weak and a soft gate caps at Mixed. These cut-offs are uncalibrated: "
            "run a set of known compounders, value traps and blow-ups through the screen before trusting them.\n"
            "- **Not sector-adjusted:** margin thresholds are absolute. Banks, insurers and REITs are blocked by "
            "default; utilities and cyclicals carry a caution.\n"
            "- **Forward valuation:** a transparent illustration built from conservative, capped growth, an exit "
            "multiple that can shrink but never expands, and a margin of safety. It is deliberately harsh on "
            "high-multiple growth stocks. Analyst targets are shown for reference and never used. The six valuation "
            "sliders sit in the Valuation tab beside the numbers they change and act as soon as you let go. The "
            "margin of safety only moves the entry price: fair value and the implied return do not depend on it, and "
            "the implied return does not depend on the required return either. The model gives no premium for quality, "
            "because the exit multiple never exceeds today's.\n"
            "- **Valuation views (inside the Valuation tab):** three more readings of the same two-year model and the same "
            "sliders. What the price needs is the yearly growth at which the model's fair value would equal today's price, "
            "so that its return equals your required return. The growth cap does not apply to it, because a figure above the "
            "cap is the point: it is what the price asks you to believe. Bear, base and bull scale the growth the model used "
            "and its exit P/E, and the bull case still stays inside the stock's own P/E and the Maximum exit P/E. The "
            "long-horizon what-if takes a growth path, a number of years and an exit P/E that you choose. They are "
            "illustrations, not forecasts or targets, they use no data beyond what the valuation already uses, and they "
            "never change a score, a label, a gate or the entry price.\n"
            "- **Look-back (inside the Valuation tab, folded):** one company's own track record, in hindsight. For each of the "
            "last few fiscal year-ends it takes that day's closing price and that year's EPS, shows the P/E then and the P/E of "
            "the same price on the EPS that came one and two years later, and sets the growth the model would have needed at "
            "that price, with your current settings, beside the growth the EPS delivered. It also shows what the price really "
            "did over those one and two years beside the change in EPS and in P/E (the price change is the EPS change times the "
            "P/E change), so a gain can be told apart as earnings growth or a rising P/E. When Yahoo sends fewer than two years "
            "of EPS, EPS is net income over today's share count and the panel says so. It uses Yahoo's annual statements, "
            "which hold only about four years, and the daily price history, which it asks for only when you tick its box. Old "
            "per-share figures can be thrown off by stock splits: the app judges, from net income and EPS, which share count "
            "Yahoo's figure is on, and shows can't check when it cannot tell. Profit includes one-off gains and losses. It "
            "says what happened to this one company, not what will happen, and it never changes a score, a label, a gate or "
            "the entry price.\n"
            "- **When Yahoo leaves out the earnings figure:** the valuation starts from Yahoo's trailing EPS. If that one field is "
            "missing, the app tries Yahoo's second EPS field, then the price divided by Yahoo's trailing P/E, then trailing net "
            "income divided by the share count, then the latest annual EPS, and the Valuation tab says which it used. A figure "
            "Yahoo did send is never replaced. If none of them is available the tab lists what the app did receive.\n"
            "- **Macro overlay (optional, off by default):** the rate links change only the required return and the "
            "exit-multiple floor inside the illustrative forward valuation, never a pillar score. The stress tests and "
            "the macro backdrop are information only, and regulation is a flag you set yourself. The caution rules and "
            "cut-offs are rules of thumb that have not been tested across market regimes.\n"
            "- **Sector & market context (optional, off by default):** a separate tab with the sector against the "
            "market, trend health, how the sector held up in past sell-offs, an all-sector leaderboard, headlines, "
            "ownership figures and a research checklist. It is information only and never changes a score, a label or "
            "a gate. In a three-year back-test on about 50 large US companies, sector trend and defensive-versus-"
            "cyclical leadership showed no reliable edge (the sample was small), so treat the tab as background for "
            "your own research.\n"
            "- **Capital allocation and company filings (inside that tab):** asset growth, capital spending against "
            "depreciation, cash paid for acquisitions, goodwill, debt and share-count changes from the annual "
            "statements, and a US company's recent SEC 8-K filings with their item codes (it needs a contact email, "
            "which the SEC asks every automated request to carry). Information only: neither changes a score, a label "
            "or a gate. Research on US companies has linked heavy investment, fast asset growth and share-financed "
            "acquisitions to weaker average returns, but those findings come from older samples, are disputed in "
            "places and have tended to weaken once published, so the figures are shown for your own due diligence "
            "and not scored.\n"
            "- **Filing notes (US companies, near the top of a result):** a short strip built from the same 8-K filings "
            "and the same contact email, whether or not the Context tab is on. It points at restatement notices (item "
            "4.02), bankruptcy filings (1.03), listing notices (3.01), triggered debt terms (2.04), auditor changes "
            "(4.01) and impairments (2.06) from the filings period, and at officer or director changes (5.02, last 90 "
            "days) and new financial obligations (2.03, last 180 days). Each row opens to a plain description, with a "
            "link to the newest filing below the strip. It is information only: it never changes a score, an entry "
            "price, a label or a gate, and an item can be routine or serious, so the filing has to be read. It does "
            "not read the commitments and guarantees in the notes of the 10-K and 10-Q, and it cannot see news that is "
            "not in a filing. A strip that is empty or absent is not an all-clear. It covers US-registered companies "
            "only.\n"
            "- **Venture projection:** revenue growth fades each year while the cost base grows more slowly, "
            "which gives a breakeven year and a funding gap. It is a what-if tool, not a forecast.\n"
            "- **Finding a company:** type a company name or a ticker symbol. Names are matched by Yahoo Finance's own "
            "search, limited to US and Indian listings, and a name that could mean more than one company shows a "
            "pick-one list instead of guessing. A ticker with an exchange ending (TCS.NS) is used exactly as typed, and "
            "if the search cannot be reached your text is used as a ticker. Finding the company never changes a "
            "score, a label or a gate.\n"
            "- **Data:** Yahoo Finance via yfinance is unofficial and can be incomplete or delayed. "
            "Compare the *Inputs* tab with the company's filings.\n"
            "- **Reduced-data mode:** Yahoo sometimes refuses its quote service to shared cloud servers such as the one "
            "this app runs on. The app then rebuilds a rougher snapshot from the annual statements, the daily price "
            "history and Yahoo's search service, and says so in a yellow notice. The price is the last daily close, "
            "the market cap uses the latest annual share count, P/E uses annual earnings per share, and the analyst and "
            "insider pillars are left out. A symbol whose sector cannot be confirmed is not rated unless you turn on the "
            f"Run anyway box, and a last price more than {REBUILD_STALE_DAYS} days old is treated as a delisted symbol."
        )
    st.caption(DISCLAIMER)
    st.caption(f"App version {APP_VERSION}. Running Streamlit {lib_version(st)} and yfinance {lib_version(yf)}. "
               "On an iPhone, tap Share in Safari and then Add to Home Screen to open it like an app.")
    show_html('<div class="sa-end"></div>')       # room below the last line, so the host's floating badges do not cover it


if __name__ == "__main__":
    main()
