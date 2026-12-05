import requests
import os


API_URL = "http://127.0.0.1:8000/predict"


CITY_LOCATIONS = {
    "Islamabad": ["12th Avenue","7th Avenue","9th Avenue","AGHOSH","Abdullah Garden","Agro Farming Scheme","Ahmed Town","Airline Avenue","Airport Enclave","B-17","Bahria Town","Bani Gala","Bhara kahu","Blue Area","Burma Town","C-18","C-19","CBR Town","Capital Enclave","Chak Shahzad","Chattar","Chirah","D-12","D-13","D-14","D-17","D-18","DHA Defence","Diplomatic Enclave","E-11","E-12","E-14","E-16","E-18","E-7","Emaar Canyon Views","Embassy Road","F-10","F-11","F-15","F-17","F-6","F-7","F-8","F-9","FECHS","Faisal Town - F-18","Frash Town","G-10","G-11","G-12","G-13","G-14","G-15","G-16","G-5","G-6","G-7","G-8","G-9","GT Road","Garden Town","Ghauri Town","Golra Mor","Golra Road","Green Avenue","Gulberg","H-11","H-12","H-13","H-15","H-9","I-10","I-11","I-12","I-13","I-14","I-16","I-8","I-9","IJP Road","Iqbal Town","Islamabad Expressway","Islamabad Highway","Jinnah Avenue","Judicial Town","Kahuta Road","Kashmir Highway","Khanna Pul","Koral Town","Korang Town","Kuri Road","Lehtarar Road","Madina Town","Margalla Town","Model Town","Mumtaz City","Murree Road","Naval Anchorage","New Shakrial","OPF Valley","Others","PWD Housing Scheme","Pakistan Town","Park Road","Park View City","Pir Sohawa","Rawal Enclave","Rawal Town","River Garden","Sangjani","Shah Allah Ditta","Shaheen Town","Shehzad Town","Sihala","Soan Garden","Spring Valley","Tarlai","Tarnol","Top City 1","University Town","Wapda Town","Zaraj Housing Scheme","Zero Point","Zone 5"],
    "Lahore": ["AWT Army Welfare Trust","Al Rehman Garden","Allama Iqbal Town","Askari","Bahria Orchard","Bahria Town","BOR - Board of Revenue Housing Society","Canal Garden","Canal View","Cantt","Cavalry Ground","Central Park Housing Scheme","Chinar Bagh","DHA 11 Rahbar","DHA City","DHA Defence","Defence Road","Divine Gardens","EME Society","Eden","Eden Avenue Extension","Eden Park","Faisal Town","Garden Town","Gulberg","Gulshan-e-Ravi","Johar Town","Jubilee Town","Kahna","LDA Avenue","LDA City","Lake City","Mall Road","Model Town","Mozang","Multan Road","Muslim Town","NFC 1","NFC 2","Nawab Town","New Muslim Town","OPF Housing Scheme","PAF Colony","PAF Society","Paragon City","Park View Villas","Punjab University Employees Society","Raiwind Road","Ring Road","Samanabad","Shadman 1","Shadman 2","Shalimar Town","State Life Housing Society","Township","Tricon Village","Upper Mall","Valencia Housing Society","Walled City","Wapda Town","Youhanabad","Zaitoon - New Lahore City","Zaman Park"],
    "Karachi": ["APP Employees Co-operative Housing Society","ASF Housing Scheme","ASF Tower","Bahria Town Karachi","Bath Island","BMCHS","Cantt","Civil Lines","Clifton","DHA City Karachi","DHA Defence","Federal B Area","Gadap Town","Garden West","Gizri","Gulistan-e-Jauhar","Gulshan-e-Iqbal Town","Gulshan-e-Malir","Jamshed Town","KDA Scheme 1","Korangi","Landhi","Liaquatabad","Malir","Manzoor Colony","Nazimabad","Naya Nazimabad","North Karachi","North Nazimabad","Old Clifton","Orangi Town","Others","PAF Housing Scheme","Qayyumabad","Saddar Town","Scheme 33","Scheme 45","Shah Faisal Town","Shahra-e-Faisal","Stadium Road","Super Highway","Tariq Road","University Road","Zamzama"],
    "Rawalpindi": ["Abdullah City","Adiala Road","Air Force Housing Society","Airport Housing Society","Askari 1","Askari 2","Askari 3","Askari 4","Askari 5","Askari 7","Askari 9","Askari 10","Askari 11","Askari 12","Askari 13","Askari 14","Askari 15","Bahria Town Rawalpindi","Cantt","Capital Smart City","Chaklala","Chaklala Scheme","Chakri Road","Civil Lines","College Road","Defence Colony","Defence Road","Dhamyal Road","Faizabad","Fazaia Colony","GT Road","Ghauri Town","Gulraiz Housing Scheme","Gulshan Abad","Gulshan-e-Iqbal","Islamabad Highway","Judicial Colony","Kahuta","Lalazar","Lalazar 2","Liaquat Colony","Mall Road","Media Town","Morgah","Murree Road","Muslim Town","Naseerabad","Others","Peshawar Road","Pindora","Pir Wadhai","Qasimabad","Race Course","Range Road","Rawal Road","Rawat","Saddar","Satellite Town","Shaheen Town","Shams Abad","Taj Residencia","Tench Bhata","Westridge"],
    "Faisalabad": ["204 Chak Road","Abdullah City","Canal Garden","Canal Road","Citi Housing Society","Civil Lines","D Ground","D Type Colony","Eden Valley","FDA City","Faisal Town","Gulberg","Gulshan Colony","Ideal Town","Iqbal Town","Jail Road","Jaranwala Road","Jhang Road","Jinnah Colony","Johar Colony","Kohinoor City","Kohinoor Town","Lalazar","Madina Town","Millat Road","Millat Town","Model Town","Motorway City","Muslim Town","Nazimabad","New Garden Town","Nishatabad","Others","Peoples Colony No 1","Peoples Colony No 2","Rachna Town","Samanabad","Satellite Town","Satiana Road","Shadman Colony","Susan Road","University Town","Wapda City","Wapda Town"]
}

PROPERTY_TYPES = ["House", "Flat", "Penthouse", "Farm House", "Room"]

# Area ranges from actual dataset
AREA_RANGES = {
    "House":      {"min": 272,  "max": 49822, "common": "1,361 – 5,445"},
    "Flat":       {"min": 272,  "max": 49822, "common": "5,990 – 15,791"},
    "Penthouse":  {"min": 817,  "max": 48461, "common": "5,309 – 26,136"},
    "Farm House": {"min": 817,  "max": 49005, "common": "10,890 – 32,670"},
    "Room":       {"min": 272,  "max": 35120, "common": "1,634 – 5,921"}
}

CITIES = list(CITY_LOCATIONS.keys())



def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def line(char="─", width=55):
    print(char * width)

def header():
    clear()
    line("═")
    print("       PAKISTAN HOUSE PRICE PREDICTOR ")
    print("          AI-Powered Real Estate Valuation")
    line("═")
    print()

def pause():
    input("\n  Press Enter to continue...")

def pick_from_list(title, options, columns=2):
    """Show numbered list and return chosen value."""
    print(f"\n  {title}:")
    line()
    for i, opt in enumerate(options, 1):
        num = f"  [{i:2}] {opt}"
        print(num)
    line()

    while True:
        try:
            choice = int(input(f"  Enter number (1-{len(options)}): "))
            if 1 <= choice <= len(options):
                return options[choice - 1]
            else:
                print(f"  Please enter a number between 1 and {len(options)}")
        except ValueError:
            print("  Please enter a valid number")

def get_int(prompt, min_val, max_val):
    """Get validated integer input."""
    while True:
        try:
            val = int(input(f"  {prompt} ({min_val}-{max_val}): "))
            if min_val <= val <= max_val:
                return val
            else:
                print(f" Enter a value between {min_val} and {max_val}")
        except ValueError:
            print("  Please enter a valid number")

def get_float(prompt, min_val, max_val, hint=""):
    """Get validated float input."""
    if hint:
        print(f"  {hint}")
    while True:
        try:
            val = float(input(f"  {prompt}: "))
            if min_val <= val <= max_val:
                return val
            else:
                print(f"  Enter a value between {min_val:,} and {max_val:,}")
        except ValueError:
            print(" Please enter a valid number")

def format_price(price):
    """Format price in PKR with crore/lac conversion."""
    if price >= 10_000_000:
        crore = price / 10_000_000
        return f"PKR {price:,.0f}\n  ≈ {crore:.2f} Crore PKR"
    else:
        lac = price / 100_000
        return f"PKR {price:,.0f}\n  ≈ {lac:.1f} Lac PKR"



def predict_price():
    header()
    print("  STEP 1 of 5 — SELECT CITY")
    city = pick_from_list("Choose your city", CITIES)

    header()
    print(f"  City: {city}")
    print(f"\n  STEP 2 of 5 — SELECT PROPERTY TYPE")
    property_type = pick_from_list("Choose property type", PROPERTY_TYPES)

    header()
    print(f"  City         : {city}")
    print(f"  Property Type: {property_type}")
    print(f"\n  STEP 3 of 5 — SELECT LOCATION IN {city.upper()}")
    locations = CITY_LOCATIONS[city]
    location = pick_from_list(f"Choose location in {city}", locations)

    header()
    print(f"  City         : {city}")
    print(f"  Property Type: {property_type}")
    print(f"  Location     : {location}")
    print(f"\n   STEP 4 of 5 — PROPERTY DETAILS")
    line()
    bedrooms = get_int("Number of Bedrooms", 1, 10)
    baths    = get_int("Number of Bathrooms", 1, 10)

    header()
    print(f"  City         : {city}")
    print(f"  Property Type: {property_type}")
    print(f"  Location     : {location}")
    print(f"  Bedrooms     : {bedrooms}")
    print(f"  Bathrooms    : {baths}")
    print(f"\n  STEP 5 of 5 — AREA SIZE")
    line()

    r = AREA_RANGES[property_type]
    hint = f"Common range for {property_type}: {r['common']} sq ft  |  Min: {r['min']:,}  Max: {r['max']:,}"
    total_area = get_float("Total Area in Square Feet", r["min"], r["max"], hint)

    # ── Send to API ──
    header()
    print("Connecting to prediction server...")
    print("Running AI model...")
    line()

    try:
        payload = {
            "property_type": property_type,
            "location":      location,
            "city":          city,
            "baths":         baths,
            "bedrooms":      bedrooms,
            "Total_Area":    total_area
        }

        response = requests.post(API_URL, json=payload, timeout=10)
        data = response.json()

        if data.get("status") == "success":
            price = data["price_numeric"]
            header()
            line("═")
            print("PREDICTION RESULT")
            line("═")
            print(f"\n  Property  : {property_type} in {location}, {city}")
            print(f"  Bedrooms  : {bedrooms}  |  Bathrooms: {baths}")
            print(f"  Area      : {total_area:,.0f} sq ft")
            line()
            print(f"\n  Estimated Price:")
            print(f"      {format_price(price)}")
            line("═")
        else:
            print(f"\n Error: {data.get('message', 'Unknown error')}")

    except requests.exceptions.ConnectionError:
        print("\n Cannot connect to server!")
        print("  Make sure app.py is running: python app.py")
    except Exception as e:
        print(f"\n Unexpected error: {e}")

    pause()






def show_area_guide():
    header()
    line("═")
    print("  AREA GUIDE — Square Feet Ranges by Property Type")
    line("═")
    print()
    print(f"  {'Type':<15} {'Min':>8} {'Max':>10}  {'Common Range'}")
    line()
    for ptype, r in AREA_RANGES.items():
        print(f"  {ptype:<15} {r['min']:>8,} {r['max']:>10,}  {r['common']} sq ft")
    line("═")
    print()
    print("  TIP: Staying within the common range gives")
    print("          the most accurate predictions!")
    line("═")
    pause()



def main_menu():
    while True:
        header()
        print("  Welcome! What would you like to do?\n")
        line()
        print("  [1]  Predict House Price")
        print("  [2]  Area Guide (sq ft ranges)")
        print("  [3]  Exit")
        line()

        choice = input("  Enter your choice (1-3): ").strip()

        if choice == "1":
            predict_price()
            elif choice == "2":
            show_area_guide()
        elif choice == "3":
            clear()
            line("═")
            print("  Thank you for using Pakistan House Price Predictor!")
            print("  Goodbye! ")
            line("═")
            break
        else:
            print("\n  Invalid choice. Please enter 1, 2, or 3.")
            pause()



if __name__ == "__main__":
    main_menu()