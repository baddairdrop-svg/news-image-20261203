"""Editorial content for THE WORLD IN ONE DAY — Thursday 3 Dec 2026.

Exactly the 32 verified stories in 12 regions locked by the
research report of 2026-12-04 and the build authorization of
2026-12-04 10:50 WIB. Africa has 0 verified stories and is not
invented. Four DATE-CHECK items stay outside the 32 and appear
only in the dated exclusion strip.

Accuracy locks:
- Kyiv: 4 killed on the morning of 3 Dec, kept separate from the
  previous day's toll.
- Nepal: only the 3,915 declared dead figure is used.
- India: Rajya Sabha vote 177-65; no seat total is printed.
- No competitor story without a primary-source check is included.

Each story tuple:
(n, tier, region, field, kicker, headline, summary, source,
 status, scene, lon, lat)
tier 1 = hero, 2 = grid card, 3 = ALSO pictogram line.
lon/lat are the map pin position (None = no pin).
"""

STORIES = [
    # ---- Heroes -------------------------------------------------
    (1, 1, "E. EUROPE", "War", "UKRAINE · KYIV",
     "Russian Drone Hits Kyiv Shopping Centre, Killing Four",
     "A morning strike on a shopping centre in Kyiv killed at "
     "least four people, the mayor said on Thursday. The toll is "
     "separate from the previous day's attacks.",
     "Reuters · Kyiv mayor", "CONFIRMED", "kyiv", 30.5, 50.4),
    (2, 1, "S. ASIA", "Politics", "INDIA · PARLIAMENT",
     "India's Upper House Passes Delimitation Bill 177–65",
     "The Rajya Sabha backed the delimitation bill by 177 votes "
     "to 65 on Thursday, advancing a redrawing of constituency "
     "boundaries ahead of future elections.",
     "Rajya Sabha vote · Inshorts", "OFFICIAL", "india", 77.2, 28.6),
    (3, 1, "E. ASIA", "Diplomacy", "CHINA · N. KOREA",
     "Kim Jong Un Wraps Up China Visit in Tianjin",
     "North Korea's leader closed his first state visit to China "
     "with a stop in Tianjin on Thursday, ending days of talks "
     "with Xi Jinping in Beijing.",
     "AP · KCNA", "CONFIRMED", "kim", 117.2, 39.1),
    # ---- Grid cards ---------------------------------------------
    (4, 2, "MID-EAST", "Energy", "IRAN · STRAIT OF HORMUZ",
     "Iran Says Tanker Hit Sea Mine in Hormuz",
     "Tehran's IRGC said on Thursday a tanker exploded after "
     "striking a sea mine in the Strait of Hormuz. No independent "
     "confirmation was reported.",
     "Reuters · IRGC statement", "CLAIM", "hormuz", 56.5, 26.5),
    (5, 2, "MID-EAST", "War", "GAZA · STABILISATION FORCE",
     "Gaza Force: 500 Troops to Rafah in 60 Days",
     "The commander of the international stabilisation force "
     "said on Thursday up to 500 personnel would deploy to Rafah "
     "within 60 days.",
     "Reuters", "OFFICIAL", "gaza", 34.3, 31.3),
    (6, 2, "E. EUROPE", "War", "RUSSIA · TATARSTAN",
     "Ukraine Claims Strike on Taneco Refinery",
     "Kyiv said on Thursday its long-range drones hit the Taneco "
     "oil refinery in Tatarstan, deep inside Russia. Moscow did "
     "not confirm the claim.",
     "Reuters · Ukrainian officials", "CLAIM", "taneco", 51.9, 55.6),
    (7, 2, "W. EUROPE", "Defence", "DENMARK · FRANCE",
     "Denmark, France Sign Nuclear Deterrence Deal",
     "Copenhagen and Paris signed a declaration on nuclear "
     "deterrence cooperation on Thursday, deepening European "
     "defence ties.",
     "Reuters", "CONFIRMED", "nuclear", 10.0, 56.5),
    (8, 2, "N. EUROPE", "Cyber", "UK · RANSOMWARE",
     "UK to Ban Hospital, School Ransom Payments",
     "London announced on Thursday a first-of-its-kind ban on "
     "ransomware payments by public bodies, aiming to make the "
     "UK the hardest place to run such attacks.",
     "GOV.UK · Reuters", "OFFICIAL", "ransom", -1.5, 52.5),
    (9, 2, "N. AMERICA", "Law", "USA · SUPREME COURT",
     "Supreme Court Hears Challenge to AR-15 Ban",
     "The US Supreme Court heard arguments on Thursday over a "
     "ban on AR-15-style rifles, testing how far states may go "
     "in restricting the weapons.",
     "US Supreme Court · reports", "CONFIRMED", "scotus", -77.0, 38.9),
    (10, 2, "S. AMERICA", "Economy", "BRAZIL · AVIATION",
     "Lula Signs Airline Aid Order of Up to R$3 Billion",
     "President Lula signed on Thursday an order opening up to "
     "R$3 billion in credit support for Brazil's airlines.",
     "Reuters", "CONFIRMED", "airline", -47.9, -15.8),
    (11, 2, "S. ASIA", "Disaster", "NEPAL · FLOODS",
     "Nepal Declares 3,915 Flood Missing Dead",
     "Nepal on Thursday formally declared 3,915 people missing "
     "since August's floods dead, allowing families to claim "
     "certificates and support.",
     "Nepal government · reports", "OFFICIAL", "nepal", 84.1, 28.2),
    (12, 2, "SE ASIA", "Disaster", "INDONESIA · NAGEKEO",
     "M5.5 Quake off Nagekeo, East Nusa Tenggara",
     "A magnitude 5.5 earthquake struck at 11:32 UTC on Thursday "
     "35 km northeast of Nagekeo at 10 km depth. BMKG said it "
     "carried no tsunami potential.",
     "BMKG", "OFFICIAL", "nagekeo", 121.4, -8.4),
    (13, 2, "SPACE", "Science", "NASA · EUROPA CLIPPER",
     "Europa Clipper Slingshots Past Earth",
     "The Jupiter-bound Europa Clipper flew by Earth on Thursday "
     "to gain speed, calibrating its instruments on the way to "
     "Jupiter's icy moon Europa.",
     "NASA", "OFFICIAL", "clipper", None, None),
    # ---- ALSO pictogram lines -----------------------------------
    (14, 3, "MID-EAST", "Politics", "ISRAEL",
     "Eisenkot's partners break with Bennett coalition",
     "", "Reuters", "CONFIRMED", "knesset", 35.2, 31.8),
    (15, 3, "MID-EAST", "War", "SAUDI ARABIA",
     "Intercepted Houthi missile debris damages Riyadh tower",
     "", "Reports", "REPORTED", "riyadh", 46.7, 24.6),
    (16, 3, "E. EUROPE", "War", "BLACK SEA",
     "Russia claims hits on two arms cargo ships off Odesa",
     "", "Reuters · Russian claim", "CLAIM", "blacksea", 30.7, 46.4),
    (17, 3, "E. EUROPE", "War", "UKRAINE",
     "Strike on Kharkiv wounds nine people",
     "", "Reports", "REPORTED", "kharkiv", 36.2, 50.0),
    (18, 3, "E. EUROPE", "Diplomacy", "GERMANY",
     "Berlin summons Russian ambassador over embassy damage",
     "", "Reuters", "CONFIRMED", "berlin", 13.4, 52.5),
    (19, 3, "E. EUROPE", "Diplomacy", "RUSSIA",
     "Moscow summons UK, French envoys over disputed transcript",
     "", "Reports", "REPORTED", "kremlin", 37.6, 55.8),
    (20, 3, "W. EUROPE", "Religion", "VATICAN",
     "Vatican commission criticises Church handling of victims",
     "", "Reuters", "CONFIRMED", "vatican", 12.5, 41.9),
    (21, 3, "N. EUROPE", "Politics", "NORWAY",
     "Chair of Norwegian Nobel Peace Prize committee removed",
     "", "Reports", "REPORTED", "nobel", 10.7, 59.9),
    (22, 3, "N. AMERICA", "Diplomacy", "CANADA",
     "Canada's Anand: support for Ukraine must not tire",
     "", "Reuters", "CONFIRMED", "ottawa", -75.7, 45.4),
    (23, 3, "N. AMERICA", "Energy", "USA",
     "Trump signs energy permitting law",
     "", "Reports", "REPORTED", "signing", -77.0, 38.9),
    (24, 3, "N. AMERICA", "Health", "USA",
     "US proposes first official definition of ultraprocessed foods",
     "", "US government · reports", "OFFICIAL", "food", -77.0, 38.9),
    (25, 3, "S. AMERICA", "Politics", "BRAZIL",
     "Congress promulgates Public Security constitutional amendment",
     "", "Brazil Congress", "OFFICIAL", "pec", -47.9, -15.8),
    (26, 3, "S. AMERICA", "Crime", "BRAZIL",
     "Rio councillor and police arrested in militia operation",
     "", "Reports", "REPORTED", "rio", -43.2, -22.9),
    (27, 3, "S. AMERICA", "Law", "BRAZIL",
     "Lula postpones Supreme Court nomination to 2027",
     "", "Reports", "REPORTED", "stf", -47.9, -15.8),
    (28, 3, "E. ASIA", "Law", "S. KOREA",
     "Supreme Court upholds ex-first lady Kim Keon Hee's 5-year term",
     "", "S. Korea Supreme Court", "OFFICIAL", "seoul", 127.0, 37.6),
    (29, 3, "SE ASIA", "Politics", "INDONESIA",
     "Prabowo arrives in Bali for New Asia Forum",
     "", "Reports", "REPORTED", "bali", 115.2, -8.8),
    (30, 3, "OCEANIA", "Economy", "NEW ZEALAND",
     "Fonterra quarterly profit NZ$498m, up 86%",
     "", "Fonterra · reports", "OFFICIAL", "fonterra", 174.8, -36.8),
    (31, 3, "OCEANIA", "Disaster", "AUSTRALIA",
     "M5.3 quake off Mackay, Queensland coast",
     "", "ABC", "REPORTED", "mackay", 149.2, -21.1),
    (32, 3, "GLOBAL", "Climate", "WMO",
     "WMO confirms strongest El Niño since records began in 1950s",
     "", "WMO", "OFFICIAL", "elnino", None, None),
]

REGION_COUNTS = [
    ("MID-EAST", 4), ("E. EUROPE", 6), ("W. EUROPE", 2),
    ("N. EUROPE", 2), ("N. AMERICA", 4), ("S. AMERICA", 4),
    ("S. ASIA", 2), ("E. ASIA", 2), ("SE ASIA", 2),
    ("OCEANIA", 2), ("GLOBAL", 1), ("SPACE", 1),
]

DATE_CHECK = (
    "DATE CHECK — not counted above: Senegal–Mauritania boat "
    "(sailed late Nov, reported 3 Dec; toll unconfirmed) · "
    "Wamena unrest (reported 3 Dec, event date unproven) · "
    "AVIC light stealth jet ('this week') · Brazil Q3 GDP "
    "(data Wed 2 Dec). Excluded: Buffett died 1 Dec; "
    "previous-day Kyiv toll kept separate."
)
