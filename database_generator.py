import json
import random
import uuid
from datetime import datetime, timedelta

random.seed(42)

# --- Configuration ---
NUM_SAMPLES = 100000
CATEGORIES = ["gas", "material"]

REAL_STORES = {
    "gas": [
        "Shell", "Exxon", "BP", "Chevron", "7-Eleven",
        "Circle K", "Marathon", "Texaco", "Mobil", "Sunoco",
        "Arco", "Valero", "Phillips 66", "Conoco", "Speedway",
        "Casey's General Store", "Kwik Trip", "Love's Travel Stops", "Pilot Flying J", "Mapco",
        "Copec", "Holiday Stationstores", "RaceTrac", "Sheetz", "Wawa",
        "Circle K Canada", "7-Eleven Canada", "Esso", "Petro-Canada", "Canadian Tire Gas+",
        "Husky Energy", "Shell Canada", "Irving Oil", "Texaco Canada", "Mobil Canada",
        "BP Canada", "Chevron Canada", "Valero Canada", "Arco Canada", "Phillips 66 Canada",
        "Conoco Canada", "Speedway Canada", "Casey's Canada", "Kwik Trip Canada", "Love's Canada",
        "Pilot Flying J Canada", "Mapco Canada", "RaceTrac Canada", "Sheetz Canada", "Wawa Canada",
        "Circle K Express", "7-Eleven Express", "Shell Express", "Exxon Express", "BP Express",
        "Chevron Express", "Marathon Express", "Texaco Express", "Mobil Express", "Sunoco Express",
        "Arco Express", "Valero Express", "Phillips 66 Express", "Conoco Express", "Speedway Express",
        "Casey's Express", "Kwik Trip Express", "Love's Express", "Pilot Flying J Express", "Mapco Express",
        "RaceTrac Express", "Sheetz Express", "Wawa Express", "Circle K Fuel", "7-Eleven Fuel",
        "Shell Fuel", "Exxon Fuel", "BP Fuel", "Chevron Fuel", "Marathon Fuel",
        "Texaco Fuel", "Mobil Fuel", "Sunoco Fuel", "Arco Fuel", "Valero Fuel",
        "Phillips 66 Fuel", "Conoco Fuel", "Speedway Fuel", "Casey's Fuel", "Kwik Trip Fuel",
        "Love's Fuel", "Pilot Flying J Fuel", "Mapco Fuel", "RaceTrac Fuel", "Sheetz Fuel",
        "Wawa Fuel", "Circle K Gas", "7-Eleven Gas", "Shell Gas", "Exxon Gas", "BP Gas"
    ],

    "material": [
        "Hunter Quarry","Collier Materials","Fairland Pit","Marble Falls Aggregate",
        "Aggregate Materials Company","Eagle Materials","TXI","Texas Materials",
        "Conners Crushed Stone","McCraw Materials","Salado Limestone & Sandstone",
        "Aguado Stone","Legend Stone","Eagle Stone Supply","151 Aggregate",
        "AusTex Aggregates","Capitol Aggregates","Vulcan Materials Company",
        "Martin Marietta","Superior Crushed Stone","Big City Crushed Concrete",
        "Arcosa Aggregates","Rogers Group Inc.","Granite Construction Supply",
        "Knife River","Johnson Rock","Alamo Concrete Products","Riverside Materials",
        "Colorado Materials Ltd.","Lhoist North America","Texas Crushed Stone",
        "United Aggregates","Youngblood Materials","MidTex Materials",
        "Summit Materials","APAC Texas Materials","RK Hall Construction",
        "San Antonio Aggregate","Southwest Materials","Texas Rock Industries",
        "Custom Stone Supply","Heldenfels Enterprises","Brazos Materials",
        "Mainland Materials","Cherry Companies","CSA Materials",
        "Reed Contracting Materials","Texas Lime Company"
    ]
}

# 200 fake store names per category
FAKE_NAMES = [
    "Sunrise", "Blue Oak", "Central Depot", "Lucky Mart", "Green Corner", "Peak", "Maple & Sons", "Union", "City", "Oakridge",
    "Silver Lane", "Redwood", "North Point", "Golden Valley", "Harbor", "Pinehill", "Cedarwood", "Highland", "Summit", "Grandview",
    "Crescent", "Ironwood", "Elm & Vine", "Morning Star", "Prairie", "Harbor Lights", "Willow Creek", "Twin Pines", "Eastwood", "Lakeside",
    "Golden Gate", "Maplewood", "Brighton", "Riverstone", "Hilltop", "Sunset", "Stonebridge", "Oakwood", "Crystal Bay", "Silver Creek",
    "Evergreen", "North Ridge", "Valley View", "Cedar Grove", "Red Oak", "Greenfield", "Maple Hill", "Summit Ridge", "Bayview", "Pine Ridge",
    "Grand Oak", "Silver Valley", "Riverbend", "Canyon View", "Willow Bay", "Golden Hill", "Harbor View", "Northfield", "Eastside", "Westwood",
    "Highland Park", "Lakewood", "Maple Lane", "Oak Valley", "Sunrise Point", "Twin Oaks", "Greenwood", "Crystal Springs", "Riverwalk", "Summit Hill",
    "Cedar Point", "Golden Oaks", "Harbor Hill", "Pinewood", "Silver Pines", "Northgate", "Eastgate", "Westgate", "Bayview", "Maple Grove",
    "Oak Hollow", "Sunset Ridge", "Twin Rivers", "Greenleaf", "Riverstone", "Crescent Valley", "Hillcrest", "Willow Glen", "Summit Grove", "Grandview Plaza",
    "Sol", "Étoile", "Bella", "Luna", "Verde", "Lumière", "Del Mar", "Oro", "Azul", "Cielo",
    "Noor", "Layali", "Qamar", "Sahra", "Rimal", "Jannah", "Ahlam", "Fajr", "Shams", "Bahr",
    "Najm", "Ward", "Zahra", "Riyadh", "Souq", "Habib", "Amal", "Malak", "Yasmin", "Fawzi",
    "Baraka", "Safa", "Hadi", "Amira", "Laila", "Nour", "Rana", "Tariq", "Oasis", "Mirage",
    "Sahara", "Marhaba", "Sultan", "Layla", "Dalia", "Rami", "Zain", "Farah", "Hanan", "Salma",
    "Alwan", "Faris", "Zayd", "Riyam", "Yara", "Noorani", "Amalina", "Najah", "Maha", "Ruqayya",
    "Solaria", "Aurora", "Celeste", "Nova", "Orion", "Lyra", "Vega", "Astra", "Serenity", "Eclipse",
    "Tempest", "Zephyr", "Nimbus", "Echo", "Sierra", "Ember", "Avalon", "Citrine", "Onyx", "Obsidian",
    "Jade", "Topaz", "Opal", "Quartz", "Marble", "Granite", "Coral", "Pearl", "Amethyst", "Garnet",
    "Ruby", "Emerald", "Sapphire", "Diamond", "Crystal", "Titan", "Phoenix", "Falcon", "Lionheart", "Silvermoon",
    "Goldenleaf", "Windspire", "Sunfall", "Starcrest", "Moonstone", "Stormpeak", "Shadowbrook", "Brightwater", "Ironclad", "Everdawn",
    "Mistvale", "Frostwood", "Thornfield", "Havenwood", "Dawnridge", "Stonehaven", "Ravenwood", "Windrider", "Skyfall", "Nightshade",
    "Sunfire", "Moonlight", "Starfall", "Riverbend", "Hillshade", "Crescenta", "Lumina", "Aqualis", "Terranova", "Venturo",
    "Orin", "Lyric", "Caden", "Selene", "Aeris", "Zephyrine", "Calista", "Thalassa", "Nerina", "Elara",
    "Solace", "Novae", "Virelia", "Oceana", "Ardella", "Lunaria", "Cyrille", "Maris", "Seraphine", "Tavira"
]


STORE_NAME_TEMPLATES = {
    "gas": [
        # Core English terms
        "{name} Fuel",
        "{name} Gas & Go",
        "{name} Station",
        "{name} Gasoline", "{name} Gas",
        "{name} Pump",
        "{name} Service", "{name} Svc",
        "{name} Energy", "{name} Power",
        "{name} Express", "{name} Xpress",
        "{name} Stop", "{name} Pit Stop",
        "{name} Fuel Center", "{name} Fuel Mart",
        "{name} Gas Hub",
        "{name} Petro", "{name} Petroleum",
        "{name} Station Service", "{name} Srv Stn",
        "{name} Gas Co.", "{name} Oil Co.",
        "{name} Pump House",
        "{name} Filling Station", "{name} F/S",
        "{name} Gas & More",
        "{name} Garage",
        "{name} Fuel & Convenience", "{name} Fuel Mart",
        "{name} Market", "{name} Depot",
        "{name} Travel Center", "{name} Truck Stop",
        "{name} Travel Plaza",

        # Arabic
        "{name} محطة",                 # Station
        "{name} وقود",                 # Fuel
        "{name} محطة وقود",             # Fuel Station

        # French
        "{name} Energie",
        "{name} Essence",
        "{name} Station-Service",

        # Italian
        "{name} Carburante",
        "{name} Benzina",
        "{name} Stazione di Servizio",

        # Spanish
        "{name} Combustible",
        "{name} Gasolinera",
        "{name} Estación de Servicio",

        # German
        "{name} Tankstelle",
        "{name} Benzin",
        "{name} Kraftstoff",

        # Other international
        "{name} Nafta",         # South America (fuel)
        "{name} GPL",           # Liquefied petroleum gas
        "{name} CNG Station",   # Compressed natural gas
        "{name} EV Charging",   # Electric vehicle charging station
        "{name} Hydrogen"       # Hydrogen fuel stop
    ],

    "material": [
        # Extraction sites
        "{name} Quarry", "{name} Qry",
        "{name} Pit",
        "{name} Mine", "{name} Mn",
        "{name} Excavation", "{name} Excav",
        "{name} Landfill", "{name} Lf",
        "{name} Borrow Pit", "{name} B Pit",

        # Material-specific
        "{name} Materials", "{name} Matls",
        "{name} Sand & Gravel", "{name} S&G",
        "{name} Rock Supply", "{name} Rock",
        "{name} Stone", "{name} Stn",
        "{name} Aggregates", "{name} Aggr",
        "{name} Ready Mix", "{name} Rdy Mix", "{name} RMX",
        "{name} Asphalt", "{name} Asph",
        "{name} Concrete", "{name} Concr", "{name} Con",
        "{name} Cement", "{name} Cmt",
        "{name} Lime", "{name} Lm",
        "{name} Granite", "{name} Grn",
        "{name} Marble", "{name} Mbl",

        # Supply & sales
        "{name} Supply", "{name} Supp",
        "{name} Supply Co.", "{name} Supp Co.",
        "{name} Distributors", "{name} Distr", "{name} Dist",
        "{name} Sales", "{name} Sls",
        "{name} Hauling", "{name} Hlg",
        "{name} Transport", "{name} Transp",
        "{name} Contractors", "{name} Constr", "{name} Cntr",
        "{name} Recycling", "{name} Recyc",

        # Business suffixes
        "{name} Company", "{name} Co.",
        "{name} LLC",
        "{name} Inc.", "{name} Inc",
        "{name} Corp", "{name} Corporation",
        "{name} Ltd.", "{name} Limited",
        "{name} Enterprises", "{name} Ent",
        "{name} Industries", "{name} Ind"
    ]
}

PAYMENT_METHODS = {
    "gas": [
        "CASH",
        # Gas station & credit cards
        "VISA ****1234", "VISA ****5678", "VISA ****9012", "VISA ****3456",
        "MASTERCARD ****4321", "MASTERCARD ****8765",
        "AMEX ****0005", "AMEX ****1111", "DISCOVER ****2222",
        "DINERS CLUB ****5555", "JCB ****7777", "UNIONPAY ****8888", "RUPAY ****9999",

        # Fuel & fleet cards
        "WEX CARD ****1010", "FUELMAN ****2020", "COMDATA ****3030",
        "SHELL FLEET ****4040", "EXXONMOBIL FLEET ****5050",

        # Digital wallets
        "APPLE PAY", "GOOGLE PAY", "SAMSUNG PAY",
        "VENMO", "PAYPAL", "CASH APP", "SQUARE PAY",
        "AMAZON PAY", "INTUIT PAY", "ALIPAY", "WECHAT PAY", "ZELLE",
        "KLARNA", "AFTERPAY"
    ],

    "material": [
        "CASH",
        # Company / corporate cards
        "VISA ****2345", "VISA ****6789",
        "MASTERCARD ****3456", "MASTERCARD ****9876",
        "AMEX ****2222", "DISCOVER ****4444", "DINERS CLUB ****9999",

        # Bank / direct transfers
        "CHECK", "WIRE TRANSFER", "ACH DEBIT", "DIRECT DEPOSIT", "MONEY ORDER",

        # Vouchers, credits & gift cards
        "VOUCHER", "GIFT CARD ****1111", "GIFT CARD ****2222",
        "STORE CREDIT ****1010", "LOYALTY CARD ****2020", "PREPAID CARD ****3030",
        "STORE CARD ****4040", "REWARD CARD ****5050", "MEMBERSHIP CARD ****6060",
        "EMPLOYEE CARD ****7070", "CORPORATE CARD ****8080", "PROMO CARD ****9090",

        # Procurement / business
        "PURCHASE ORDER", "NET30", "NET60", "HOUSE ACCOUNT", "ACCOUNT BILLING"
    ]
}



SLOGANS = { 
    
    "gas": [
        "Thank you for shopping!",
        "Visit us again!",
        "We appreciate your business.",
        "Have a great day!",
        "Come back soon!",
        "Your satisfaction is our priority.",
        "Thanks for choosing us!",
        "Enjoy your purchase!",
        "Shop smart, save big!",
        "We value your patronage.",
        "Thanks for stopping by!",
        "See you next time!",
        "Your business means a lot to us.",
        "Stay safe and healthy!",
        "Happy shopping!",
        "Making your day brighter!",
        "Quality you can trust.",
        "Serving you with a smile.",
        "Thank you for your loyalty!",
        "Hope to see you again soon!",
        # Multilingual examples for diversity
        "¡Gracias por su compra!",          # Spanish
        "¡Vuelva pronto!",                  # Spanish
        "Merci pour votre visite!",         # French
        "À bientôt!",                        # French
        "Grazie per averci scelto!",        # Italian
        "Torna a trovarci presto!",          # Italian
        "شكراً لتسوقكم معنا!",               # Arabic
        "نأمل أن نراكم مرة أخرى قريباً!",     # Arabic
        "Enjoy every moment!",  
        "Bringing happiness to your day!",
        "Shopping made easy!",
        "We love serving you!"
    ],
"material": [
        # English
        "Building Dreams, One Load at a Time!",
        "Materials You Can Count On!",
        "Strong Foundations Start Here!",
        "From Quarry to Construction Site!",
        "Heavy Loads, Delivered Right!",
        "Quality Materials for Every Project!",
        "Your Project, Our Priority!",
        "Strength You Can Build On!",
        "Reliable Loads, Every Time!",
        "Moving Dirt and Rocks, So You Don't Have To!",
        
        # Spanish
        "Construyendo Sueños, Una Carga a la Vez!",
        "Materiales en los que Puede Confiar!",
        "Fundaciones Fuertes Comienzan Aquí!",
        "De la Cantera al Sitio de Construcción!",
        "Cargas Pesadas, Entregadas Correctamente!",
        
        # French
        "Des Matériaux Fiables Pour Chaque Projet!",
        "Vos Fondations, Notre Priorité!",
        "Du Carrière au Chantier, Nous Livrons!",
        "Chargements Lourds, Livrés Correctement!",
        
        # German
        "Starke Materialien für Ihr Bauprojekt!",
        "Zuverlässige Lieferung, Jedes Mal!",
        "Von der Grube zur Baustelle, Wir Liefern!",
        "Bauen Sie Auf Qualität!",
        
        # Optional mix
        "Le béton est livré à temps!",
        "Carga pesada, entrega segura!",
        "Bauprojekte beginnen hier!"
    ]
}

ITEM_POOLS = {
"gas": [
    # Regular / Unleaded
    "Regular Gas", "REG GAS", "REGULAR", "REG", "R", 
    "Unleaded", "Unleaded Gas", "UNL", "UNL GAS", 
    "UNLEADED 85", "UNLEADED 86", "UNLEADED 87", "UNLEADED 88", "UNLEADED 89",
    "UNLEADED 90", "UNLEADED 91", "UNLEADED 92", "UNLEADED 93",
    "PUMP UNLEADED", "PUMP REG", "PUMP REGULAR", "PUMP UNL 87", "PUMP 87",
    # Midgrade / Plus
    "Midgrade", "MID", "MID GAS", "Mid Gasoline",
    "PLUS", "PLUS GAS", "UNLEADED PLUS", "UNL PLUS",
    "PUMP PLUS", "PUMP MID", "PUMP MIDGRADE",

    # Premium / Super
    "Premium Gas", "PREMIUM", "PRM GAS", "PRM", "SUP", 
    "SUPER", "Super Gas", "Super Unleaded", "Supreme", "ULTRA",
    "V-POWER", "VPOWER", "93 OCTANE", "91 OCTANE",
    "PUMP PREMIUM", "PUMP PRM", "PUMP SUP", "PUMP 91", "PUMP 93",

    # Diesel
    "Diesel", "DSL", "DIE", "DIESEL FUEL", "DIESEL GAS",
    "Biodiesel", "BIO", "B20", "B20 Diesel", 
    "ULSD", "Ultra Low Sulfur Diesel", 
    "OFF ROAD DIESEL", "DYED DIESEL", 
    "PUMP DSL", "PUMP DIESEL", "PUMP B20", "PUMP ULSD",

    # Ethanol blends
    "E85 Ethanol", "E85", "E-85", "Ethanol Fuel", 
    "E10", "E15", "E20", "E30", "E50",
    "Flex Fuel", "FFV", 
    "PUMP E85", "PUMP E15", "PUMP E10", 

    # Propane & others
    "Propane", "PROP", "LPG", "Autogas",
    "Natural Gas", "CNG", "LNG", 
    "DEF", "Diesel Exhaust Fluid", "PUMP DEF",

    # Generic pump entries often seen
    "PUMP 1", "PUMP 2", "PUMP 3", "PUMP 4", "PUMP 5", "PUMP 6", "PUMP 7", "PUMP 8", 
    "PUMP 9", "PUMP 10", "PUMP #1", "PUMP #2", "PUMP #3", "PUMP #4", 
    "FUEL PUMP", "PUMP FUEL", "PUMP GAS"

    # Snacks / Drinks
    "Chocolate Bar","CHOC BAR","Candy","CNDY","Gum","GUM","Potato Chips","CHIPS","Pretzels","PRETZ",
    "Soda","SD","Coke","COKE","Pepsi","PEPSI","Diet Coke","DIET COKE","Iced Tea","ICD TEA",
    "Energy Drink","ENG DRK","Water Bottle","WTR","Sports Drink","SPD DRK","Coffee","COF",
    "Protein Bar","PROT BAR","Jerky","JERKY","Trail Mix","TRAIL MIX","Electrolyte Drink","ELECT DRK",

    # Car / Truck Accessories / Services
    "Car Wash","CAR WASH","Air Freshener","AIR FRSH","Windshield Washer Fluid","WS FLUID",
    "Motor Oil","MOT OIL","Tire Inflator","TIRE INFL","Road Map","ROAD MAP","Windshield Wiper","WS WIPER",
    "Gas Can","GAS CAN","Ice Bag","ICE BAG","Flashlight","FLASH",

    # Truck-specific / Diesel Transport Items
    "AdBlue","Truck Wash","Truck Stop Shower","Restroom Fee","Air Compressor","Truck Battery","Engine Coolant",
    "Transmission Fluid","Grease","Trailer Chain","Mud Flaps","Wheel Chocks","CB Radio","DEF Refill","Coolant Additive",
    "Windshield Washer Concentrate","Fuel Additive","Anti-Freeze","Hydraulic Fluid"
],
"material": [
    # Aggregates & Base
    "Road Base", "RD BASE", "RDB", "BASE", "RD-BS",
    "Flex Base", "FLEX BASE", "FLX-BS", "F-BS",
    "Limestone", "LIME", "LIMESTONE", "LMST", "LS",
    "Crushed Limestone", "CRUSH LIME", "C-LIME", "CLS",
    "Crushed Concrete", "CRUSH CONC", "CRC", "C-CNC",
    "Recycled Asphalt", "REC ASPH", "RAP", "R-ASPH",
    "Caliche", "CALICHE", "CAL", "CA",
    "Aggregate", "AGG", "AGGR", "AGGREGATE",
    "Select Aggregate", "SEL AGG", "S-AGG", "SA",
    "Rip Rap", "RIPRAP", "R-RAP", "RR",
    "Pea Gravel", "PEA GRVL", "P-GRV", "PG",
    "Oversize Rock", "OS ROCK", "OVSZ RCK", "OSR",
    "Crusher Fines", "CRUSH FINES", "C-FINES", "CF",
    "Decomposed Granite", "DEC GRAN", "DG", "D-GRAN", "DGR",
    "Screened Rock", "SCRN ROCK", "SCR ROCK", "SR",
    "Road Gravel", "RD GRAVEL", "R-GRV", "RG",
    "Washed Gravel", "WSH GRVL", "WASH GRAVEL", "WG",
    "Shot Rock", "SHOT ROCK", "S-ROCK", "SRK",
    "Pit Run", "PIT RUN", "PR", "PITR",
    "Blended Base", "BLEND BASE", "B-BASE", "BB",
    "Bank Run", "BANK RUN", "BR", "BKR",
    "Drain Rock", "DRN ROCK", "DR ROCK", "DR",
    "Fine Aggregate", "FINE AGG", "F-AGG", "FA",
    "Coarse Aggregate", "COARSE AGG", "C-AGG", "CA",
    "Gravel Base", "GRAVEL BASE", "G-BS", "GB",
    "Decomposed Granite Base", "DG BASE", "DGB"

    # Sand Types
    "Sand", "SAND", "SND", "SD",
    "Play Sand", "PLY SAND", "P-SND", "PS",
    "Masonry Sand", "MAS SAND", "M-SND", "MS",
    "Concrete Sand", "CONC SAND", "C-SND", "CS",
    "Utility Sand", "UTIL SAND", "U-SND", "US",
    "Washed Sand", "WSH SAND", "WASH SND", "WS",
    "River Sand", "RIV SAND", "R-SND", "RS",
    "Sand Mix", "SAND MIX", "S-MIX", "SMX",
    "Fine Sand", "FINE SAND", "F-SND", "FS",
    "Coarse Sand", "COARSE SAND", "C-SND", "CSND",
    "Fill Sand", "FILL SAND", "F-SND", "FSND",
    "Utility Fill Sand", "UTIL FILL SAND", "UF-SND", "UFS",
    "Playground Sand", "PG SAND", "P-GSND", "PGS"

    # Granite & Stone
    "Decomposed Granite", "DEC GRAN", "DG", "D-GRAN", "DGR",
    "Granite Base", "GRAN BASE", "GB", "G-BS",
    "Crushed Stone", "CR STONE", "C-STN", "CR-STN",
    "River Rock", "RIV ROCK", "RR", "R-ROCK",
    "Landscape Rock", "LSC ROCK", "L-ROCK", "LR",
    "Washed Rock", "WSH ROCK", "WSHR", "WR",
    "Rip Rap", "RIPRAP", "R-RAP", "RR",
    "Shot Rock", "SHOT ROCK", "S-ROCK", "SRK",
    "Screened Rock", "SCRN ROCK", "SCR ROCK", "SR",
    "Oversize Rock", "OS ROCK", "OVSZ RCK", "OSR",
    "Crushed Granite", "CRUSH GRAN", "C-GRAN", "CG",
    "Granite Chips", "GRAN CHIPS", "G-CHIPS", "GC",
    "Decorative Stone", "DEC STONE", "D-STN", "DS",
    "Flagstone", "FLAGSTONE", "FLG", "FS",
    "Pea Gravel", "PEA GRVL", "P-GRV", "PG",
    "Crusher Fines", "CRUSH FINES", "C-FINES", "CF"

    # Soil & Dirt
    "Fill Material", "FILL", "FILL MAT", "F-MAT", "FM",
    "Common Fill", "COMM FILL", "C-FILL", "CF",
    "Select Fill", "SEL FILL", "S-FILL", "SF",
    "Topsoil", "TOPSOIL", "TOP SOIL", "TS",
    "Organic Topsoil", "ORG SOIL", "ORG TOP", "OTS",
    "Loam", "LOAM", "LM", "L-DRT",
    "Dillo Dirt", "DILLO", "DD", "D-DRT",
    "Clay", "CLAY", "CLY", "CL",
    "Black Dirt", "BLK DIRT", "B-DRT", "BD",
    "Sandy Loam", "SANDY LOAM", "S-LOAM", "SL",
    "Red Dirt", "RED DIRT", "R-DRT", "RD",
    "Garden Soil", "GARDEN SOIL", "G-SOIL", "GS",
    "Brown Soil", "BROWN SOIL", "BRN SOIL", "BS",
    "Topsoil Blend", "TOP BLEND", "TS BLEND", "TB",
    "Subsoil", "SUBSOIL", "SUB", "SS",
    "Earth Fill", "EARTH FILL", "E-FILL", "EF",
    "Compost Blend", "COMP BLEND", "CB", "C-BLEND",
    "Mulch Soil Mix", "MULCH SOIL", "M-SOIL", "MSM"

    # Landscaping / Specialty
    "Mulch", "MULCH", "MLCH", "MCH",
    "Colored Mulch", "COL MULCH", "C-MLCH", "CM",
    "Compost", "COMP", "CMPS", "CMPST",
    "Soil Mix", "SOIL MIX", "MIX SOIL", "SMX",
    "Garden Soil", "GARDEN SOIL", "G-SOIL", "GS",
    "Landscape Rock", "LSC ROCK", "L-ROCK", "LR",
    "Washed Rock", "WASH ROCK", "WSH RCK", "WR",
    "River Rock", "RIV ROCK", "R-ROCK", "RRK",
    "Decomposed Granite", "DEC GRAN", "DG", "D-GRAN", "DGR",
    "Flagstone", "FLAGSTONE", "FLG", "FS",
    "Decorative Stone", "DEC STONE", "D-STN", "DS",
    "Pea Gravel", "PEA GRVL", "P-GRV", "PG",
    "Crusher Fines", "CRUSH FINES", "C-FINES", "CF",
    "Bark Nuggets", "BARK NUG", "BN", "B-N",
    "Wood Chips", "WOOD CHIP", "WC", "WCH",
    "Cypress Mulch", "CYP MULCH", "C-MULCH", "CMX",
    "Pine Bark", "PINE BARK", "PB", "P-B",
    "Rubber Mulch", "RUBBER MULCH", "R-MULCH", "RM",
    "Compost Blend", "COMP BLEND", "CB", "C-BLEND",
    "Topsoil Blend", "TOP BLEND", "TB", "TS BLEND"

    # Concrete & Asphalt
    "Ready-Mix Concrete", "READY MIX", "RMC", "RMX",
    "Ready-Mix Concrete - YDS", "Ready-Mix Concrete - CY",
    "Concrete Bags", "CONC BAG", "C-BAG", "CB",
    "Concrete Bags - BAG", "Concrete Bags - PLT",
    "Sackcrete", "SACKCRETE", "SACK", "SC",
    "Sackcrete - BAG", "Sackcrete - PLT",
    "Asphalt", "ASPH", "ASPHALT", "ASP",
    "Asphalt - TN", "Asphalt - CY", "Asphalt - LD",
    "Hot Mix", "HOT MIX", "H-MIX", "HM",
    "Hot Mix - TN", "Hot Mix - CY", "Hot Mix - LD",
    "Cold Mix", "COLD MIX", "C-MIX", "CM",
    "Cold Mix - TN", "Cold Mix - CY", "Cold Mix - LD",
    "Concrete Blocks", "CMU", "BLOCK", "C-BLK",
    "Concrete Blocks - PALLET", "Concrete Blocks - LD",
    "Mortar", "MORTAR", "MRT", "MR",
    "Mortar - BAG", "Mortar - PLT",
    "Grout", "GROUT", "GRT", "GT",
    "Grout - BAG", "Grout - PLT",
    "Fibercrete", "FIBERCRETE", "F-CRETE", "FC",
    "Fibercrete - BAG", "Fibercrete - PLT",
    "Reinforced Concrete", "R-CONC", "RC", "R-C",
    "Reinforced Concrete - YDS", "Reinforced Concrete - CY"

    # Metals & Structural
    "Rebar", "REBAR", "RB", "R-BAR",
    "Rebar - TN", "Rebar - LD",
    "Steel Beams", "STEEL BEAM", "STL BM", "SB",
    "Steel Beams - TN", "Steel Beams - LD",
    "I-Beams", "I-BEAM", "IBEAM", "IB",
    "I-Beams - TN", "I-Beams - LD",
    "Steel Pipe", "STL PIPE", "S-PIPE", "SP",
    "Steel Pipe - FT", "Steel Pipe - TN", "Steel Pipe - LD",
    "Metal Sheets", "MTL SHEET", "M-SHT", "MS",
    "Metal Sheets - TN", "Metal Sheets - PLT", "Metal Sheets - LD",
    "Angle Iron", "ANGLE IRON", "A-IRON", "AI",
    "Angle Iron - TN", "Angle Iron - LD",
    "Hollow Structural Sections", "HSS", "H-S", "HSS",
    "HSS - TN", "HSS - LD",
    "Aluminum Sheets", "AL SHEET", "ALUM SHEET", "AS",
    "Aluminum Sheets - PLT", "Aluminum Sheets - TN",
    "Copper Pipe", "CU PIPE", "COPPER PIPE", "CP",
    "Copper Pipe - FT", "Copper Pipe - TN",
    "Galvanized Pipe", "GALV PIPE", "G-PIP", "GP",
    "Galvanized Pipe - FT", "Galvanized Pipe - TN"

    # Lumber & Wood
    "Lumber", "LUMBER", "LMBR", "LMB",
    "Lumber - BD FT", "Lumber - PLT", "Lumber - LD",
    "Plywood", "PLYWOOD", "PLY", "PW",
    "Plywood - SHEET", "Plywood - PLT", "Plywood - LD",
    "OSB", "OSB BOARD", "OSB PANEL",
    "OSB - SHEET", "OSB - PLT", "OSB - LD",
    "Timbers", "TIMBER", "TMBR", "TMB",
    "Timbers - BD FT", "Timbers - PLT", "Timbers - LD",
    "Dimensional Lumber", "DIM LUMBER", "DIM LMBR", "DL",
    "Dimensional Lumber - BD FT", "Dimensional Lumber - PLT",
    "Laminated Veneer Lumber", "LVL", "LAM VEN LMBR",
    "LVL - BD FT", "LVL - PLT",
    "Decking Boards", "DECK BOARD", "DECK BD", "DB",
    "Decking Boards - BD FT", "Decking Boards - PLT",
    "Fence Boards", "FENCE BOARD", "FEN BD", "FB",
    "Fence Boards - BD FT", "Fence Boards - PLT",
    "Hardwood", "HARDWOOD", "HW", "HDW",
    "Hardwood - BD FT", "Hardwood - PLT"

    # Pipe & Utility
    "PVC Pipe", "PVC", "PVC PIPE", "PVC-P",
    "PVC Pipe - FT", "PVC Pipe - TN", "PVC Pipe - LD",
    "HDPE Pipe", "HDPE", "HDPE PIPE", "H-P",
    "HDPE Pipe - FT", "HDPE Pipe - TN", "HDPE Pipe - LD",
    "Concrete Pipe", "CONC PIPE", "C-PIPE", "CP",
    "Concrete Pipe - FT", "Concrete Pipe - TN", "Concrete Pipe - LD",
    "Storm Pipe", "STORM PIPE", "ST-P", "SPP",
    "Storm Pipe - FT", "Storm Pipe - TN", "Storm Pipe - LD",
    "Culverts", "CULVERT", "CULV", "CV",
    "Culverts - FT", "Culverts - TN", "Culverts - LD",
    "Steel Pipe", "STL PIPE", "S-PIPE", "SP",
    "Steel Pipe - FT", "Steel Pipe - TN", "Steel Pipe - LD",
    "Cast Iron Pipe", "CI PIPE", "CAST PIPE", "CIP",
    "Cast Iron Pipe - FT", "Cast Iron Pipe - TN", "Cast Iron Pipe - LD",
    "Corrugated Pipe", "CORR PIPE", "CORRUG PIPE", "CPIP",
    "Corrugated Pipe - FT", "Corrugated Pipe - TN", "Corrugated Pipe - LD",
    "PVC Conduit", "PVC CONDUIT", "PVC COND", "PCD",
    "PVC Conduit - FT", "PVC Conduit - TN"

    # Pallets / Misc
    "Bricks", "BRICKS", "BRK", "BR",
    "Bricks - PALLET", "Bricks - LD",
    "Concrete Blocks", "CMU", "BLOCK", "C-BLK",
    "Concrete Blocks - PALLET", "Concrete Blocks - LD",
    "Stone Blocks", "STN BLOCK", "S-BLK",
    "Stone Blocks - PALLET", "Stone Blocks - LD",
    "Pallets", "PALLET", "PLT", "PAL",
    "Pallets - LD", "Pallets - PLT",
    "Bags of Cement", "CEMENT BAG", "CEM BAG", "CBG",
    "Bags of Cement - BAG", "Bags of Cement - PLT",
    "Grout", "GROUT", "GRT", "GT",
    "Grout - BAG", "Grout - PLT",
    "Mortar", "MORTAR", "MRT", "MR",
    "Mortar - BAG", "Mortar - PLT",
    "Sandbags", "SAND BAG", "S-BAG", "SB",
    "Sandbags - BAG", "Sandbags - PLT",
    "Precast Panels", "PRECAST PANEL", "PC PANEL", "PCP",
    "Precast Panels - PLT", "Precast Panels - LD",
    "Paving Stones", "PAVING STONE", "P-STN", "PS",
    "Paving Stones - PALLET", "Paving Stones - LD",
    "Flagstone", "FLAGSTONE", "FLG", "FS",
    "Flagstone - PALLET", "Flagstone - LD",
    "Roofing Shingles", "ROOF SHINGLES", "R-SHING", "RS",
    "Roofing Shingles - BUNDLE", "Roofing Shingles - PLT"

    # Liquids & Site Needs
    "Water", "WATER", "H2O", "WTR",
    "Water - GAL", "Water - TN", "Water - TRK",
    "Treated Water", "TREAT H2O", "TR-H2O",
    "Treated Water - GAL", "Treated Water - TN", "Treated Water - TRK",
    "Diesel", "DIESEL", "DSL", "D",
    "Diesel - GAL", "Diesel - TN", "Diesel - TRK",
    "Gasoline", "GAS", "FUEL", "GSL",
    "Gasoline - GAL", "Gasoline - TN", "Gasoline - TRK",
    "Chemical Additives", "CHEM ADD", "C-ADD",
    "Chemical Additives - GAL", "Chemical Additives - TN", "Chemical Additives - TRK",
    "Admixtures", "ADMIXTURE", "ADMIX", "ADM",
    "Admixtures - GAL", "Admixtures - TN", "Admixtures - TRK",
    "Antifreeze", "ANTIFREEZE", "AF", "AFZ",
    "Antifreeze - GAL", "Antifreeze - TN",
    "Fuel Additives", "FUEL ADD", "F-ADD", "FA",
    "Fuel Additives - GAL", "Fuel Additives - TN",
    "Liquid Cement", "LIQ CEMENT", "LC", "L-CMT",
    "Liquid Cement - GAL", "Liquid Cement - TN"

    # Haul-Off & Waste
    "Haul-Off", "HAUL-OFF", "HO", "H/O", "HAUL",
    "Haul-Off - CY", "Haul-Off - TN", "Haul-Off - LD",
    "Debris Haul-Off", "DEBRIS HO", "DB-HO", "DHO",
    "Debris Haul-Off - CY", "Debris Haul-Off - TN", "Debris Haul-Off - LD",
    "Construction Debris", "CONST DEBRIS", "CDB", "C-DEB",
    "Construction Debris - CY", "Construction Debris - TN", "Construction Debris - LD",
    "Concrete Haul-Off", "CONC HO", "C-HO", "CHO",
    "Concrete Haul-Off - CY", "Concrete Haul-Off - TN", "Concrete Haul-Off - LD",
    "Asphalt Haul-Off", "ASPH HO", "A-HO", "AHO",
    "Asphalt Haul-Off - CY", "Asphalt Haul-Off - TN", "Asphalt Haul-Off - LD",
    "Mixed Load Haul-Off", "MIX HO", "M-HO", "MHO",
    "Mixed Load Haul-Off - CY", "Mixed Load Haul-Off - TN", "Mixed Load Haul-Off - LD",
    "Scrap Metal Haul-Off", "SCRAP HO", "S-HO", "SMHO",
    "Scrap Metal Haul-Off - CY", "Scrap Metal Haul-Off - TN", "Scrap Metal Haul-Off - LD",
    "Brush Haul-Off", "BRUSH HO", "B-HO", "BRHO",
    "Brush Haul-Off - CY", "Brush Haul-Off - TN", "Brush Haul-Off - LD",
    "Dirt Haul-Off", "DIRT HO", "DRT-HO", "DHO",
    "Dirt Haul-Off - CY", "Dirt Haul-Off - TN", "Dirt Haul-Off - LD",
    "Tree Debris", "TREE DEBRIS", "TR-DEB", "TD",
    "Tree Debris - CY", "Tree Debris - TN", "Tree Debris - LD",
    "Scrap Wood", "SCRAP WOOD", "S-WOOD", "SW",
    "Scrap Wood - CY", "Scrap Wood - TN", "Scrap Wood - LD",
    "Asbestos Waste", "ASBESTOS", "ASB WASTE", "AW",
    "Asbestos Waste - TN", "Asbestos Waste - LD",
    "Land Clearing Debris", "LC DEBRIS", "L-C DEB", "LCD",
    "Land Clearing Debris - CY", "Land Clearing Debris - TN", "Land Clearing Debris - LD"
]}

# --- Address Configuration ---
STREET_NAMES = [
    "St", "Ave", "Blvd", "Ln", "Way", "Pl", "Rd", "Dr", "Ct", "Terrace", "Circle",
    "Parkway", "Trail", "Loop", "Crescent", "Square", "Alley", "Pass", "Pike",
    "Highway", "Expressway", "Esplanade", "Walk", "Row", "Gate", "Place", "Crossing",
    "Driveway", "Quay", "Close", "Mews", "Promenade", "Byway", "Causeway", "Arcade",
    "Bend", "Grove", "Heights", "Knoll", "Ridge", "View", "Hill", "Terr", "Cove",
    "Harbor", "Meadow", "Wayne", "Track", "Run", "Point", "Landing", "Loopway",
    "Frontage", "Esq", "Path", "Rowe", "Cres", "Bypass", "Vale", "Bay", "Dale"
]

CITIES = [
    "Marble Falls", "Austin", "San Marcos", "Dallas", "Houston", "Fort Worth",
    "New York", "Los Angeles", "Chicago", "Miami", "San Francisco", "Seattle",
    "Boston", "Atlanta", "Denver", "Philadelphia", "Las Vegas", "Orlando",
    "Phoenix", "San Diego", "Portland", "Minneapolis", "Detroit", "Baltimore",
    "Washington", "Sacramento", "New Orleans", "St. Louis", "Charlotte", "Nashville",
    "Toronto", "Vancouver", "Montreal", "Ottawa", "Calgary", "Edmonton", "Quebec City",
    "London", "Manchester", "Birmingham", "Liverpool", "Leeds", "Glasgow", "Edinburgh",
    "Paris", "Lyon", "Marseille", "Nice", "Toulouse", "Berlin", "Munich", "Frankfurt",
    "Hamburg", "Cologne", "Rome", "Milan", "Naples", "Turin", "Venice", "Florence",
    "Madrid", "Barcelona", "Seville", "Valencia", "Lisbon", "Porto", "Dublin", "Cork",
    "Sydney", "Melbourne", "Brisbane", "Perth", "Adelaide", "Auckland", "Wellington",
    "Christchurch", "Cape Town", "Johannesburg", "Durban", "Pretoria", "Cairo",
    "Alexandria", "Casablanca", "Marrakech", "Tokyo", "Osaka", "Kyoto", "Seoul",
    "Busan", "Shanghai", "Beijing", "Hong Kong", "Singapore", "Bangkok", "Mumbai",
    "Delhi", "Bangalore", "Kolkata", "Jakarta", "Manila", "Hanoi", "Ho Chi Minh City"
]

STATES = [
    "AL", "AK", "AZ", "AR", "CA", "CO", "CT", "DE", "FL", "GA",
    "HI", "ID", "IL", "IN", "IA", "KS", "KY", "LA", "ME", "MD",
    "MA", "MI", "MN", "MS", "MO", "MT", "NE", "NV", "NH", "NJ",
    "NM", "NY", "NC", "ND", "OH", "OK", "OR", "PA", "RI", "SC",
    "SD", "TN", "TX", "UT", "VT", "VA", "WA", "WV", "WI", "WY"
]

ZIP_RANGE = (10000, 99999)
PHONE_PREFIX_RANGE = (200, 999)
PHONE_MID_RANGE = (100, 999)
PHONE_SUFFIX_RANGE = (1000, 9999)

# --- Distractor Lines for Receipts ---
DISTRACTOR_LINES = [
    # Short notes / driver instructions
    "Load accepted",
    "Checked OK",
    "No issues",
    "Pending inspection",
    "Driver note: deliver ASAP",
    "Verify weight",
    "Hold for customer",
    "Extra caution",
    "Unload at dock 3",
    "Special instructions apply",
    "Awaiting confirmation",
    "Temperature check required",
    "Hazardous material",
    "Fragile load",
    "Confirm paperwork",
    "Follow safety protocol",
    "Deliver between 8AM-5PM",
    "Keep upright",
    "Do not stack",
    "Seal verified",
    "Scan upon arrival",
    "Driver signature required",
    "Check load before departure",
    
    # Legal / disclaimer style
    "By accepting this ticket, driver/company rep. acknowledges load is legal",
    "Driver/company rep. assumes full responsibility for weight and safety",
    "DELIVERY INFO F.O.B. COLORADO MATERIALS",
    "Driver/company rep. has the right to refuse load and request reload",
    "Load verified as per company policy",
    "All materials delivered as per contract terms",
    "Carrier responsible for safe transport",
    "Weight and quantity confirmed by scale operator",
    "Ticket does not guarantee load condition beyond acceptance",
    "Load acceptance subject to inspection",
    "Company not liable for delays due to weather or road conditions"
]


TICKET_LABELS = [
    # Ticket variants
    "Ticket #", "TICKET #", "Ticket No.", "Tkt #", "Tkt No.", "Ticket", "Tkt",

    # Invoice variants
    "Invoice #", "INVOICE #", "Invoice No.", "Inv #", "Inv No.", "Invoice", "Inv"
]

TRUCK_LABELS = [
    "Truck", "Vehicle", "Hauler", "Unit",
    "Truck No.", "Truck #", "Veh", "Veh No.", "Trailer", "Trailer No.", "Trlr", "Trlr No.",
    "Power Unit", "Power #", "Rig", "Rig No.", "Truck ID", "Unit No.", "Equipment", "Equip No."
]
CARRIER_LABELS = [
    "Carrier", "Shipping", "Transport", "Logistics",
    "Carrier Name", "Shipper", "Freight", "Freight Co.", "Transportation", "Transport Co.",
    "Hauling Co.", "Trucking Co.", "Delivery", "Dispatcher", "Fleet", "Fleet Operator"
]
WEIGHMASTER_LABELS = [
    "Weighmaster", "Scale Operator", "Inspector", "Check",
    "Scale Clerk", "Scale House", "Weight Inspector", "Weight Clerk",
    "Scale Manager", "Weight Station", "Scale Tech", "Inspection Officer", "Weigh Clerk"
]

FIRST_NAMES = [
    # English / unisex
    "Kendall", "Alex", "Jordan", "Taylor", "Morgan", "Casey", "Jamie",
    "Riley", "Cameron", "Avery", "Peyton", "Quinn", "Skyler", "Dakota",
    "Reese", "Blake", "Logan", "Harper", "Rowan", "Sydney", "Emerson",
    "Finley", "Hayden", "Payton", "Jesse", "Toby", "Spencer", "Elliot",
    "Kai", "Sawyer", "Micah", "Drew", "Shawn", "Corey", "Brett", "Devon",
    "Shane", "Tristan", "Cody", "Rory", "Alexis", "Case", "Jamie-Lee",
    "Marley", "Kris", "Sam", "Robin", "Taylor-Jay", "Jordan-Lee", "Logan",
    "Hunter", "Blair", "Sky", "Justice", "River",

    # Spanish / Latinx
    "Mateo", "Santiago", "Diego", "Juan", "Luis", "Carlos", "José", "Miguel",
    "Andrés", "Javier", "Fernando", "Alejandro", "Emilio", "Hugo", "Rafael",
    "Lucia", "Isabella", "Camila", "Sofia", "Valentina", "Mariana", "Ana",
    "Catalina", "Gabriel", "Daniel", "Marcos", "Esteban", "Ricardo",
    "Paola", "Elena", "Diego", "Alonso", "Mateus", "Francisco", "Lorena",
    "Juliana", "Ignacio", "Renata", "Emilia", "Victor", "Sebastian",

    # Arabic / Middle Eastern
    "Omar", "Ali", "Hassan", "Ahmed", "Khalid", "Youssef", "Tariq", "Salim",
    "Nabil", "Fahad", "Ibrahim", "Rami", "Zayd", "Samir", "Amir", "Layla",
    "Aisha", "Fatima", "Zahra", "Noor", "Mariam", "Huda", "Leila", "Yasmin",
    "Noura", "Sana", "Rania", "Aya", "Dina", "Hana", "Malik", "Anwar",
    "Jamal", "Lina", "Taher", "Sami", "Farah", "Iman", "Mona", "Rashid",
    
    # Additional Global / Diverse
    "Akira", "Hanae", "Yuki", "Sven", "Lars", "Ingrid", "Anya", "Nikolai",
    "Viktor", "Elina", "Oleg", "Sergei", "Adele", "Clara", "Isak", "Mika",
    "Jin", "Min", "Seo", "Tari", "Kiran", "Arjun", "Priya", "Levi", "Noa",
    "Eli", "Amira", "Zain", "Rafael", "Mateo", "Alma", "Sami", "Rina"
]
LAST_NAMES = [
    # English / Anglo
    "Henderson", "Smith", "Johnson", "Brown", "Taylor", "Anderson", "Thomas",
    "Jackson", "White", "Harris", "Martin", "Thompson", "Moore", "Clark",
    "Lewis", "Walker", "Robinson", "Hall", "Allen", "Young",

    # Spanish / Latinx
    "Barcenas", "Garcia", "Martinez", "Lopez", "Hernandez", "Gonzalez",
    "Rodriguez", "Perez", "Sanchez", "Ramirez", "Diaz", "Torres", "Flores",
    "Rivera", "Mendoza", "Castillo", "Morales", "Vargas", "Silva", "Cruz",

    # Arabic / Middle Eastern
    "Hassan", "Ali", "Khalid", "Omar", "Youssef", "Salim", "Nabil", "Fahad",
    "Ibrahim", "Rami", "Zayed", "Jamal", "Taher", "Farah", "Hussein",
    "Mahmoud", "Abdullah", "Kader", "Rashid", "Nour",

    # Global / Misc
    "Lee", "Kim", "Nguyen", "Patel", "Singh", "Yamamoto", "Kobayashi",
    "Ivanov", "Petrov", "Johansson", "Larsen", "Bianchi", "Ricci", "Muller",
    "Schmidt", "Kovacs", "Novak", "Olsen", "Martins", "Costa", "Silva",
    "Rossi", "Moreau", "Dubois", "Hansen", "Fischer"
]
TRUCK_COMPANY_SUFFIXES = [
    "Trucking", "Hauling", "Logistics", "Transport", "Delivery",
    "Freight", "Trucking Services", "Transport Co.", "Express", "Cargo",
    "Freight Lines", "Movers", "Transport Solutions", "Haulage",
    "Shipping", "Distribution", "Logistics Group", "Cargo Services",
    "Transport & Supply", "Freight Co.", "Rapid Transit", "Global Transport",
    "Truck Lines", "Heavy Haul", "Express Hauling"
]

# --- Helper Functions ---
def random_date(start_year=2019, end_year=2025):
    start = datetime(start_year, 1, 1)
    end = datetime(end_year, 12, 31)
    delta = end - start
    rand_days = random.randrange(delta.days)
    rand_seconds = random.randrange(24*3600)
    return start + timedelta(days=rand_days, seconds=rand_seconds)

def format_price(val):  return f"{val:.2f}"

def maybe_ocr_noise(s, prob=0.08):
    if random.random() > prob: return s
    transforms = [
        lambda x: x.replace("t", "1").replace("T","1"),
        lambda x: x.replace("o", "0").replace("O","0"),
        lambda x: x.replace("l", "1").replace("I","1"),
        lambda x: x.replace("a", "@"),
        lambda x: x.replace("e", "3"),
        lambda x: x[:-1] if len(x)>3 else x
    ]
    return random.choice(transforms)(s)

def add_heavy_noise(text: str) -> str:
    noisy = []
    for word in text.split():
        if random.random() < 0.15: word = word[: max(2, len(word)//2)]
        if random.random() < 0.15: word = ''.join(c.upper() if random.random() < 0.5 else c.lower() for c in word)
        if random.random() < 0.1 and len(word) > 3: 
            idx = random.randrange(len(word))
            word = word[:idx] + word[idx+1:]
        if random.random() < 0.1:
            word += random.choice(["*", "#", "-", ".", ","])
        noisy.append(word)
    return " ".join(noisy)

def shuffle_receipt_text(text: str, line_prob=0.2, word_prob=0.15) -> str:
    """
    Simulate OCR messiness by shuffling lines and words with some probability.
    
    line_prob: chance to swap two lines
    word_prob: chance to shuffle words in a line
    """
    lines = text.split("\n")

    # Shuffle some lines
    for i in range(len(lines)):
        if random.random() < line_prob and len(lines) > 1:
            j = random.randrange(len(lines))
            lines[i], lines[j] = lines[j], lines[i]

    # Shuffle words inside some lines
    for i, line in enumerate(lines):
        words = line.split()
        if random.random() < word_prob and len(words) > 1:
            random.shuffle(words)
            lines[i] = " ".join(words)

    return "\n".join(lines)

def random_company():
    name = random.choice(FAKE_NAMES)
    street_num = random.randint(100, 999)
    street = random.choice(STREET_NAMES)
    city = random.choice(CITIES)
    state = random.choice(STATES)
    zip_code = random.randint(*ZIP_RANGE)
    phone = f"{random.randint(*PHONE_PREFIX_RANGE)}-{random.randint(*PHONE_MID_RANGE)}-{random.randint(*PHONE_SUFFIX_RANGE)}"
    return f"{name} Inc.- {street_num} {street}\n{city}, {state} {zip_code}\n{phone}"

def generate_store_name(category: str) -> str:
    if random.random() < 0.5: return random.choice(REAL_STORES[category])
    template = random.choice(STORE_NAME_TEMPLATES[category])
    name = random.choice(FAKE_NAMES)
    return template.format(name=name)

def generate_address() -> str:
    street_number = random.randint(100, 999)
    street = random.choice(STREET_NAMES) 
    city = random.choice(CITIES)
    state = random.choice(STATES)
    zip_code = random.randint(*ZIP_RANGE)
    return f"{street_number} {street}, {city}, {state} {zip_code}"

def generate_ticket_number():
    return random.randint(10000, 99999)

CUSTOMER_PREFIXES = ["CASHSALE", "Cash Sale", "CashSale", "CASH SALE", "C4SHSALE"]
SEPARATORS = ["-", ":", " ", "—", ""]  # dash, colon, space, em dash

def generate_customer_info(category: str = "material"):
    """
    Generate realistic customer info for receipts.
    Includes numeric ID + company name + sale type.
    """
    customer_id = random.randint(100, 9999)  # numeric ID
    company_name = random.choice(FAKE_NAMES).upper()
    
    # Sale type variants
    sale_type_options = ["CASH SALE", "Cash Sale", "CashSale", "C4SHSALE"]
    sale_type = random.choice(sale_type_options)

    sep1 = random.choice(SEPARATORS)
    sep2 = random.choice(SEPARATORS)
    # Combine like real tickets
    if random.random() < 0.6:  # 60% chance to include numeric ID first
        customer_line = f"CUSTOMER{sep1}{customer_id} {company_name}{sep2}{sale_type}"
    else:
        customer_line = f"CUSTOMER{sep1}{company_name}{sep2}{sale_type}-{customer_id}"
    
    # Maybe add OCR noise
    customer_line = maybe_ocr_noise(customer_line, prob=0.05)
    
    return customer_line

def generate_truck_info():
    info = []

    # Truck / Unit
    if random.random() < 0.9:
        label = random.choice(TRUCK_LABELS)
        sep = random.choice(SEPARATORS)
        info.append(f"{label}{sep}{random.randint(1000,9999)}")

    # Carrier / Freight (use first, last, or full name + suffix)
    if random.random() < 0.8:
        label = random.choice(CARRIER_LABELS)
        sep = random.choice(SEPARATORS)
        # Pick a name source
        name_source = random.choice([FIRST_NAMES, LAST_NAMES, FAKE_NAMES])
        name = random.choice(name_source)
        suffix = random.choice(TRUCK_COMPANY_SUFFIXES)
        info.append(f"{label}{sep}{name} {suffix}")

    # Weighmaster / Scale (numeric ID or optional name)
    if random.random() < 0.7:
        label = random.choice(WEIGHMASTER_LABELS)
        sep = random.choice(SEPARATORS)
        # Sometimes just a number, sometimes a name
        if random.random() < 0.6:
            info.append(f"{label}{sep}{random.randint(100,999)}")
        else:
            name_source = random.choice([FIRST_NAMES, LAST_NAMES, FAKE_NAMES])
            name = random.choice(name_source)
            info.append(f"{label}{sep}{name}")
            
                # Optional OCR-style distractor line
    if random.random() < 0.3:
        distractor = random.choice(DISTRACTOR_LINES)
        info.append(distractor)

    return info

# --- Line Items ---

def generate_line_item(category: str):
    """Single line item."""
    item_name = random.choice(ITEM_POOLS[category])
    if category == "gas":
        unit = "GAL"
        qty = round(random.uniform(60, 300), 2)
        price = round(random.uniform(3.00, 5.00), 2)
    else:
        unit = random.choice(["TN", "CY", "LD", "LOAD"])
        if unit == "TN":
            qty = round(random.uniform(10, 30), 2)
            price = round(random.uniform(10, 50), 2)
        elif unit == "CY":
            qty = round(random.uniform(5, 20), 2)
            price = round(random.uniform(20, 80), 2)
        elif unit == "LD":
            qty = random.randint(1, 3)
            price = round(random.uniform(300, 600), 2)
        else:
            qty = random.randint(1, 5)
            price = round(random.uniform(400, 800), 2)
    total_price = round(price * qty, 2)
    line_text = (
        f"{item_name} Unit:{unit} Qty:{qty} "
        f"Price:${format_price(price)} Amount:${format_price(total_price)}"
    )
    line_text = maybe_ocr_noise(line_text, prob=0.06)
    return line_text, total_price

def generate_multi_loads(category: str):
    """Return multiple line items for one material receipt."""
    num_loads = random.randint(1, 4)  # multi-loads per receipt
    all_lines = []
    subtotal = 0.0
    for _ in range(num_loads):
        num_items = random.randint(1,6)
        for _ in range(num_items):
            line_text, total_price = generate_line_item(category)
            all_lines.append(line_text)
            subtotal += total_price
    return all_lines, subtotal

DATE_FORMATS = [
    "%Y-%m-%d %H:%M:%S",  # 2025-09-26 14:22:01
    "%m/%d/%Y %I:%M:%S %p",  # 09/26/2025 02:22:01 PM
    "%m/%d/%Y",  # 09/26/2025
    "%Y-%m-%d",  # 2025-09-26
]

def generate_ticket_label(ticket_number=None):
    """Return a ticket line with random label format."""
    label = random.choice(TICKET_LABELS)
    number = ticket_number if ticket_number else generate_ticket_number()
    sep = random.choice(SEPARATORS)
    return f"{label}{sep}{number}"

def generate_receipt_date():
    """Return a date line with random format."""
    dt = random_date()
    fmt = random.choice(DATE_FORMATS)
    date_str = dt.strftime(fmt)
    label_options = ["Date", "DATE", "Time", ""]
    label = random.choice(label_options)
    sep = random.choice(SEPARATORS)
    if label:
        return f"{label}{sep}{date_str}"
    return date_str

# --- MAIN RECEIPT FUNCTION ---
def generate_receipt(category: str, noisy: bool = False):
    dt = random_date()
    dt_str = generate_receipt_date()

    # --- Line Items ---
    if category == "material":
        lines, subtotal = generate_multi_loads(category)
    else:
        line_text, total_price = generate_line_item(category)
        lines = [line_text]
        subtotal = total_price

    subtotal = round(subtotal,2)
    tax_rate = random.choice([0.06,0.07,0.08,0.09])
    if category=="material" and random.random() < 0.2:
        tax_rate = 0.0
    tax = round(subtotal * tax_rate,2)
    total = round(subtotal + tax,2)
    payment = random.choice(PAYMENT_METHODS[category])

    store_name = generate_store_name(category).upper()
    address = generate_address()
    ticket_number = generate_ticket_number()
    customer_info = generate_customer_info()
    truck_info = generate_truck_info() if category=="material" else []

    # --- Header ---
    header_fields = [store_name, address, f"Date: {dt_str}", f"{generate_ticket_label()}{ticket_number}", customer_info]
    if category=="material":
        header_fields.extend(truck_info)
    if random.random() < 0.4:
        header_fields.append(random.choice(SLOGANS[category]))

    # Shuffle middle lines & optionally add PO numbers
    middle_lines = lines.copy()
    if category=="material" and random.random() < 0.5:
        middle_lines.append(f"PO #{random.randint(10000,99999)}")
    random.shuffle(middle_lines)

    use_dollar = random.choice(["", "$"])

    # --- Footer ---
    footer_fields = [
        "Subtotal: " + use_dollar + format_price(subtotal),
        "Tax: " + use_dollar + format_price(tax),
        "Total: " + use_dollar + format_price(total),
        "Payment: " + payment
    ]
    random.shuffle(footer_fields)

    raw_text = "\n".join(header_fields + middle_lines + footer_fields)
    if noisy:
        raw_text = add_heavy_noise(raw_text)
    raw_text = shuffle_receipt_text(raw_text)  # OCR realism

    ocr_confidence = round(random.uniform(0.75,0.99),3)

    return {
        "id": str(uuid.uuid4()),
        "raw_text": raw_text,
        "label": 1 if category == "material" else 0,
        "metadata": {
            "ocr_confidence": ocr_confidence,
            "generated_at": datetime.utcnow().isoformat()+"Z"
        }
    }
    
# --- GENERATE DATASET ---
samples = []
per_cat_base = NUM_SAMPLES // len(CATEGORIES)
extras = NUM_SAMPLES - per_cat_base * len(CATEGORIES)

for cat in CATEGORIES:
    n = per_cat_base + (1 if extras > 0 else 0)
    extras = max(0, extras-1)
    for _ in range(n):
        noisy_flag = random.random() < 0.5
        samples.append(generate_receipt(cat, noisy=noisy_flag))

random.shuffle(samples)

# --- SAVE JSONL ---
output_path = "receipts_dataset.jsonl"
with open(output_path, "w", encoding="utf-8") as f:
    for s in samples:
        f.write(json.dumps(s, ensure_ascii=False)+"\n")

print(f"Generated {len(samples)} receipts and saved to {output_path}")