states_3 = {
    "WA": (980, 994),
    "CA": (900, 961),
    "NV": (889, 899),
    "ID": (832, 839),
    "WY": (820, 831),
    "NM": (870, 884),
    "AR": (716, 729),
    "LA": (700, 715),
    "TN": (370, 385),
    "VA": (201, 246),
    "WV": (247, 269),
    "PA": (150, 196),
    "HI": (967, 969),
    "AK": (995, 999),
    "MN": (550, 567),
    "MS": (380, 397),
}

states_2 = {
    "OR": (97, 97),
    "UT": (84, 84),
    "AZ": (85, 86),
    "MT": (59, 59),
    "CO": (80, 81),
    "ND": (58, 58),
    "SD": (57, 57),
    "NE": (68, 69),
    "KS": (66, 67),
    "OK": (73, 74),
    "TX": (75, 79),
    "IA": (50, 52),
    "MO": (63, 65),
    "WI": (53, 54),
    "IL": (60, 62),
    "MI": (48, 49),
    "IN": (46, 47),
    "OH": (43, 45),
    "KY": (40, 42),
    "AL": (35, 36),
    "GA": (30, 31),
    "FL": (32, 34),
    "SC": (29, 29),
    "NC": (27, 28),
    "NY": (10, 14),
    "ME": (3, 4),
}

def lookup_state(zipcode: str) -> str | None:
    z = zipcode.strip()
    if not z.isdigit() or len(z) < 2:
        return None
    
    # American Samoa only has one zipcode
    if z == '96799':
        return 'AS'

    # 3 digit
    if len(z) >= 3:
        z3 = int(z[:3])
        for abbrev, (start, end) in states_3.items():
            if start <= z3 <= end:
                return abbrev

    # 2 digits
    z2 = int(z[:2])
    for abbrev, (start, end) in states_2.items():
        if start <= z2 <= end:
            return abbrev

    return None

def main():
    zipcode = input("Enter a zipcode: ")
    state = lookup_state(zipcode)
    print("The state is:" , state if state else "Unknown or invalid zipcode range")

main()