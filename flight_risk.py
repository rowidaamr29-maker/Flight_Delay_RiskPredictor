"""
flight_risk.py - the logic behind the traveler app (no Streamlit in here, so it can be tested alone).

app.py imports this file. Both files sit in the project root.
Unknown airline / airport codes are shown as the raw code, so nothing breaks if a code is missing
from the two dictionaries below. Add names freely: code -> (Arabic, English).
"""
import numpy as np
import pandas as pd

AIRLINE_COL = "Airline IATA Code"
DEST_COL = "DestinationAirportIATACode"
MIN_ROUTE_FLIGHTS = 10      # a route (airline + destination) needs this many past flights to be offered
MAX_HOUR_GAP = 3            # when comparing airlines, only use departures within this many hours

COLORS = {"Low": "#34d399", "Medium": "#fbbf24", "High": "#f87171"}
SOFT = {"Low": "rgba(52,211,153,.14)", "Medium": "rgba(251,191,36,.14)", "High": "rgba(248,113,113,.16)"}
BLUE = "#38bdf8"          # main chart colour (sky blue)
NEUTRAL = "#5b7194"       # bars close to the average
INK = "#e8eefc"           # light text on the dark theme
ACCENT = "#2dd4bf"        # teal accent
RED = "#ef4444"

AIRLINES = {
    "MS": ("مصر للطيران", "EgyptAir"), "SM": ("إير كايرو", "Air Cairo"),
    "UJ": ("المصرية للطيران العالمية", "AlMasria Universal"), "NE": ("نسمة للطيران", "Nesma Airlines"),
    "E5": ("العربية للطيران مصر", "Air Arabia Egypt"), "G9": ("العربية للطيران", "Air Arabia"),
    "SV": ("السعودية", "Saudia"), "XY": ("طيران ناس", "flynas"), "KU": ("الكويتية", "Kuwait Airways"),
    "J9": ("طيران الجزيرة", "Jazeera Airways"), "QR": ("القطرية", "Qatar Airways"),
    "EK": ("طيران الإمارات", "Emirates"), "EY": ("الاتحاد للطيران", "Etihad"),
    "FZ": ("فلاي دبي", "flydubai"), "GF": ("طيران الخليج", "Gulf Air"), "WY": ("الطيران العُماني", "Oman Air"),
    "RJ": ("الملكية الأردنية", "Royal Jordanian"), "ME": ("طيران الشرق الأوسط", "MEA"),
    "TK": ("التركية", "Turkish Airlines"), "PC": ("بيغاسوس", "Pegasus"), "ET": ("الإثيوبية", "Ethiopian"),
    "LH": ("لوفتهانزا", "Lufthansa"), "BA": ("الخطوط البريطانية", "British Airways"),
    "AF": ("إير فرانس", "Air France"), "KL": ("كيه إل إم", "KLM"), "LX": ("سويس", "Swiss"),
    "OS": ("النمساوية", "Austrian"), "AZ": ("إيتا إيرويز", "ITA Airways"), "SU": ("إيروفلوت", "Aeroflot"),
    "AT": ("الملكية المغربية", "Royal Air Maroc"), "TU": ("التونسية", "Tunisair"),
}

AIRPORTS = {
    "CAI": ("القاهرة", "Cairo"), "HBE": ("الإسكندرية (برج العرب)", "Alexandria (Borg El Arab)"),
    "HRG": ("الغردقة", "Hurghada"), "SSH": ("شرم الشيخ", "Sharm El Sheikh"), "LXR": ("الأقصر", "Luxor"),
    "ASW": ("أسوان", "Aswan"), "RMF": ("مرسى علم", "Marsa Alam"), "SPX": ("سفنكس", "Sphinx"),
    "JED": ("جدة", "Jeddah"), "RUH": ("الرياض", "Riyadh"), "DMM": ("الدمام", "Dammam"),
    "MED": ("المدينة المنورة", "Madinah"), "TIF": ("الطائف", "Taif"), "AHB": ("أبها", "Abha"),
    "DXB": ("دبي", "Dubai"), "DWC": ("دبي (آل مكتوم)", "Dubai (Al Maktoum)"), "AUH": ("أبوظبي", "Abu Dhabi"),
    "SHJ": ("الشارقة", "Sharjah"), "DOH": ("الدوحة", "Doha"), "KWI": ("الكويت", "Kuwait"),
    "BAH": ("البحرين", "Bahrain"), "MCT": ("مسقط", "Muscat"), "AMM": ("عمّان", "Amman"),
    "BEY": ("بيروت", "Beirut"), "BGW": ("بغداد", "Baghdad"), "EBL": ("أربيل", "Erbil"),
    "IST": ("إسطنبول", "Istanbul"), "SAW": ("إسطنبول (صبيحة)", "Istanbul (Sabiha)"),
    "LHR": ("لندن (هيثرو)", "London (Heathrow)"), "CDG": ("باريس", "Paris"), "FRA": ("فرانكفورت", "Frankfurt"),
    "MUC": ("ميونخ", "Munich"), "AMS": ("أمستردام", "Amsterdam"), "FCO": ("روما", "Rome"),
    "MAD": ("مدريد", "Madrid"), "BCN": ("برشلونة", "Barcelona"), "ATH": ("أثينا", "Athens"),
    "VIE": ("فيينا", "Vienna"), "ZRH": ("زيورخ", "Zurich"), "ADD": ("أديس أبابا", "Addis Ababa"),
    "KRT": ("الخرطوم", "Khartoum"), "CMN": ("الدار البيضاء", "Casablanca"), "TUN": ("تونس", "Tunis"),
    "ALG": ("الجزائر", "Algiers"), "JFK": ("نيويورك", "New York"), "YYZ": ("تورونتو", "Toronto"),
}


# Codes that appear in the Dhaka (DAC) dataset the demo is trained on.
AIRLINES.update({
    "BG": ("بيمان بنجلاديش", "Biman Bangladesh"), "BS": ("يو إس بنجلا", "US-Bangla"),
    "2A": ("إير أسترا", "Air Astra"), "VQ": ("نوفو إير", "Novoair"),
    "AI": ("إير إنديا", "Air India"), "6E": ("إنديجو", "IndiGo"), "SG": ("سبايس جيت", "SpiceJet"),
    "UL": ("سريلانكان", "SriLankan"), "SQ": ("الخطوط السنغافورية", "Singapore Airlines"),
    "TG": ("التايلاندية", "Thai Airways"), "MH": ("الماليزية", "Malaysia Airlines"),
    "CX": ("كاثي باسيفيك", "Cathay Pacific"), "CZ": ("جنوب الصين", "China Southern"),
    "AK": ("إير آسيا", "AirAsia"), "OD": ("باتيك إير", "Batik Air"), "TR": ("سكوت", "Scoot"),
    "KB": ("دروك إير", "Drukair"), "3K": ("جيت ستار آسيا", "Jetstar Asia"), "BI": ("الملكية البروناوية", "Royal Brunei"),
})
AIRPORTS.update({
    "DAC": ("دكا", "Dhaka"), "CGP": ("شيتاجونج", "Chattogram"), "CXB": ("كوكس بازار", "Cox's Bazar"),
    "ZYL": ("سيلهت", "Sylhet"), "JSR": ("جيسور", "Jashore"), "RJH": ("راجشاهي", "Rajshahi"),
    "BZL": ("باريسال", "Barishal"), "SPD": ("سيدبور", "Saidpur"),
    "CCU": ("كولكاتا", "Kolkata"), "DEL": ("دلهي", "Delhi"), "BOM": ("مومباي", "Mumbai"),
    "MAA": ("تشيناي", "Chennai"), "HYD": ("حيدر آباد", "Hyderabad"), "KTM": ("كاتماندو", "Kathmandu"),
    "CMB": ("كولومبو", "Colombo"), "MLE": ("ماليه", "Male"), "PBH": ("بارو", "Paro"),
    "BKK": ("بانكوك", "Bangkok"), "KUL": ("كوالالمبور", "Kuala Lumpur"), "SIN": ("سنغافورة", "Singapore"),
    "HKG": ("هونج كونج", "Hong Kong"), "CAN": ("قوانغتشو", "Guangzhou"), "KMG": ("كونمينغ", "Kunming"),
    "DMK": ("بانكوك (دون موانج)", "Bangkok (Don Mueang)"), "ICN": ("سول", "Seoul"), "NRT": ("طوكيو", "Tokyo"),
    "TPE": ("تايبيه", "Taipei"), "BWN": ("بروناي", "Brunei"),
})


def _name(table, code, lang):
    if code in table:
        ar, en = table[code]
        return f"{ar if lang == 'ar' else en} ({code})"
    return str(code)


def airline_label(code, lang="ar"):
    return _name(AIRLINES, code, lang)


def airport_label(code, lang="ar"):
    return _name(AIRPORTS, code, lang)


def risk_level(p, q1, q3):
    return "Low" if p <= q1 else ("Medium" if p <= q3 else "High")


def verdict(p, thr):
    """The yes / no prediction: 1 = likely delayed."""
    return int(p >= thr)


# ----------------------------------------------------------------------------
# What the traveler can choose (built only from routes that really existed)
# ----------------------------------------------------------------------------
def airlines_for_destination(bundle, dest):
    return sorted(bundle["routes_by_dest"].get(dest, []))


def destinations_by_popularity(bundle):
    return sorted(bundle["routes_by_dest"], key=lambda d: -bundle["dest_flights"].get(d, 0))


def hours_for_route(bundle, airline, dest):
    return bundle["route_hours"].get(f"{airline}|{dest}") or list(range(24))


# ----------------------------------------------------------------------------
# Turning a traveler's choices into one row for the model
# ----------------------------------------------------------------------------
def traveler(bundle):
    """The model made for a traveler (schema v2): only airline, destination, hour and day of week."""
    return bundle["traveler"]


def build_row(bundle, airline, dest, date, hour):
    t = traveler(bundle)
    row = {AIRLINE_COL: airline, DEST_COL: dest, "hour": int(hour), "day_of_week": int(date.weekday())}  # Monday = 0
    return pd.DataFrame([row])[t["inputs"]]


def score(bundle, rows):
    t = traveler(bundle)
    return t["model"].predict_proba(rows[t["inputs"]])[:, 1]


def assess(bundle, airline, dest, date, hour):
    t = traveler(bundle)
    p = float(score(bundle, build_row(bundle, airline, dest, date, hour))[0])
    return p, risk_level(p, t["q1"], t["q3"])


# ----------------------------------------------------------------------------
# Extra help for the traveler
# ----------------------------------------------------------------------------
def day_profile(bundle, airline, dest, date):
    """Risk for every departure hour this airline really flies to this destination."""
    hours = hours_for_route(bundle, airline, dest)
    rows = pd.concat([build_row(bundle, airline, dest, date, h) for h in hours], ignore_index=True)
    p = score(bundle, rows)
    return pd.DataFrame({"hour": hours, "p": p,
                         "level": [risk_level(x, traveler(bundle)["q1"], traveler(bundle)["q3"]) for x in p]})


def compare_airlines(bundle, dest, date, hour):
    """Same destination and day: risk for each airline, using its departure closest to the chosen hour."""
    out = []
    for a in airlines_for_destination(bundle, dest):
        hours = hours_for_route(bundle, a, dest)
        h = min(hours, key=lambda x: abs(x - hour))
        if abs(h - hour) > MAX_HOUR_GAP:
            continue
        p, lvl = assess(bundle, a, dest, date, h)
        out.append({"airline": a, "hour": h, "p": p, "level": lvl})
    return pd.DataFrame(out).sort_values("p").reset_index(drop=True) if out else pd.DataFrame(
        columns=["airline", "hour", "p", "level"])


def route_history(bundle, airline, dest):
    s = bundle["route_stats"].get(f"{airline}|{dest}")
    return s if s and s["flights"] >= 30 else None


def month_is_covered(bundle, date):
    return date.month in bundle["months_covered"]
