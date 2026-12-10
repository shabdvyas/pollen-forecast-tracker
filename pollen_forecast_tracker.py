"""Pollen Forecast Tracker - check pollen levels by city and season.

Sample pollen data (grains per cubic metre) for tree, grass and weed
pollen in four Indian cities. Levels follow the standard
low / moderate / high / very high scale. No API, no internet needed.
"""

# city -> season -> (tree, grass, weed) grains per m3
DATA = {
    "delhi": {
        "spring": (320, 180, 60), "summer": (90, 260, 140),
        "autumn": (70, 60, 210), "winter": (40, 20, 30),
    },
    "mumbai": {
        "spring": (150, 220, 90), "summer": (80, 190, 120),
        "autumn": (60, 90, 160), "winter": (50, 40, 50),
    },
    "bengaluru": {
        "spring": (180, 140, 70), "summer": (120, 200, 100),
        "autumn": (90, 80, 130), "winter": (60, 50, 40),
    },
    "jaipur": {
        "spring": (290, 160, 80), "summer": (70, 230, 150),
        "autumn": (50, 70, 190), "winter": (30, 20, 25),
    },
}

LEVELS = [
    (0, 49, "Low", "Enjoy the outdoors!"),
    (50, 149, "Moderate", "Sensitive people may notice symptoms."),
    (150, 299, "High", "Keep windows closed; shower after being outside."),
    (300, 99999, "Very High", "Stay indoors if possible; take allergy "
                              "medicine as advised by your doctor."),
]


def level(count):
    for lo, hi, name, advice in LEVELS:
        if lo <= count <= hi:
            return name, advice
    return "Low", ""


def forecast(city, season):
    city = city.lower()
    season = season.lower()
    if city not in DATA:
        return None, f"Unknown city. Try: {', '.join(DATA)}"
    if season not in DATA[city]:
        return None, f"Unknown season. Try: spring, summer, autumn, winter"
    counts = dict(zip(("Tree", "Grass", "Weed"), DATA[city][season]))
    worst = max(counts, key=counts.get)
    return (counts, worst), None


def show(city, season):
    result, error = forecast(city, season)
    if error:
        print(error)
        return
    counts, worst = result
    print(f"Pollen forecast - {city.title()}, {season.title()}")
    print(f"{'Type':<8}{'Grains/m3':>12}{'Level':>14}")
    print("-" * 36)
    for name, count in counts.items():
        lvl, _ = level(count)
        print(f"{name:<8}{count:>12}{lvl:>14}")
    print("-" * 36)
    _, advice = level(counts[worst])
    print(f"Highest: {worst} pollen. {advice}")


def demo():
    print("Pollen Forecast Tracker (demo)")
    print("-" * 40)
    show("delhi", "spring")
    print()
    show("mumbai", "summer")


def main():
    print("=== Pollen Forecast Tracker ===")
    print("Cities:", ", ".join(sorted(DATA)))
    city = input("City: ").strip()
    season = input("Season (spring/summer/autumn/winter): ").strip()
    print()
    show(city, season)


if __name__ == "__main__":
    import sys
    if "--demo" in sys.argv:
        demo()
    else:
        main()
