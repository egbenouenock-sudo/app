import asyncio
import unicodedata
import flet as ft


# ============================================================
# FONCTION POUR ENLEVER LES ACCENTS
# ============================================================
def enlever_accents(texte):
    return "".join(
        caractere
        for caractere in unicodedata.normalize("NFD", texte)
        if unicodedata.category(caractere) != "Mn"
    )


# ============================================================
# BASE DES NUMÉROS D'URGENCE
# ============================================================
base_de_donner_pays = {
    "Afghanistan": {"drapeau": "🇦🇫", "police": "119", "ambulance": "102", "pompiers": "119"},
    "Afrique du Sud": {"drapeau": "🇿🇦", "police": "10111", "ambulance": "10177", "pompiers": "10177"},
    "Albanie": {"drapeau": "🇦🇱", "police": "129", "ambulance": "127", "pompiers": "128"},
    "Algérie": {"drapeau": "🇩🇿", "police": "1548", "ambulance": "14", "pompiers": "14"},
    "Allemagne": {"drapeau": "🇩🇪", "police": "110", "ambulance": "112", "pompiers": "112"},
    "Andorre": {"drapeau": "🇦🇩", "police": "110", "ambulance": "118", "pompiers": "118"},
    "Angola": {"drapeau": "🇦🇴", "police": "113", "ambulance": "112", "pompiers": "115"},
    "Anguilla": {"drapeau": "🇦🇮", "police": "911", "ambulance": "911", "pompiers": "911"},
    "Antigua-et-Barbuda": {"drapeau": "🇦🇬", "police": "911", "ambulance": "911", "pompiers": "911"},
    "Arabie saoudite": {"drapeau": "🇸🇦", "police": "999", "ambulance": "997", "pompiers": "998"},
    "Argentine": {"drapeau": "🇦🇷", "police": "911", "ambulance": "107", "pompiers": "100"},
    "Arménie": {"drapeau": "🇦🇲", "police": "102", "ambulance": "103", "pompiers": "101"},
    "Aruba": {"drapeau": "🇦🇼", "police": "911", "ambulance": "911", "pompiers": "911"},
    "Australie": {"drapeau": "🇦🇺", "police": "000", "ambulance": "000", "pompiers": "000"},
    "Autriche": {"drapeau": "🇦🇹", "police": "133", "ambulance": "144", "pompiers": "122"},
    "Azerbaïdjan": {"drapeau": "🇦🇿", "police": "102", "ambulance": "103", "pompiers": "101"},
    "Bahamas": {"drapeau": "🇧🇸", "police": "911", "ambulance": "911", "pompiers": "911"},
    "Bahreïn": {"drapeau": "🇧🇭", "police": "999", "ambulance": "999", "pompiers": "999"},
    "Bangladesh": {"drapeau": "🇧🇩", "police": "999", "ambulance": "999", "pompiers": "999"},
    "Barbade": {"drapeau": "🇧🇧", "police": "211", "ambulance": "511", "pompiers": "311"},
    "Belgique": {"drapeau": "🇧🇪", "police": "101", "ambulance": "112", "pompiers": "112"},
    "Belize": {"drapeau": "🇧🇿", "police": "911", "ambulance": "911", "pompiers": "911"},
    "Bénin": {
        "drapeau": "🇧🇯", "police": "117", "ambulance": "112",
        "pompiers": "118", "CNHU-HKM Cotonou": "+229 21 30 06 56"
    },
    "Bermudes": {"drapeau": "🇧🇲", "police": "911", "ambulance": "911", "pompiers": "911"},
    "Biélorussie": {"drapeau": "🇧🇾", "police": "102", "ambulance": "103", "pompiers": "101"},
    "Birmanie (Myanmar)": {"drapeau": "🇲🇲", "police": "199", "ambulance": "192", "pompiers": "191"},
    "Bolivie": {"drapeau": "🇧🇴", "police": "110", "ambulance": "118", "pompiers": "119"},
    "Bosnie-Herzégovine": {"drapeau": "🇧🇦", "police": "122", "ambulance": "124", "pompiers": "123"},
    "Botswana": {"drapeau": "🇧🇼", "police": "999", "ambulance": "997", "pompiers": "998"},
    "Brésil": {"drapeau": "🇧🇷", "police": "190", "ambulance": "192", "pompiers": "193"},
    "Brunei": {"drapeau": "🇧🇳", "police": "993", "ambulance": "991", "pompiers": "995"},
    "Bulgarie": {"drapeau": "🇧🇬", "police": "112", "ambulance": "112", "pompiers": "112"},
    "Burkina Faso": {"drapeau": "🇧🇫", "police": "17", "ambulance": "112", "pompiers": "18"},
    "Burundi": {"drapeau": "🇧🇮", "police": "117", "ambulance": "112", "pompiers": "118"},
    "Cambodge": {"drapeau": "🇰🇭", "police": "117", "ambulance": "119", "pompiers": "118"},
    "Cameroun": {"drapeau": "🇨🇲", "police": "117", "ambulance": "119", "pompiers": "118"},
    "Canada": {"drapeau": "🇨🇦", "police": "911", "ambulance": "911", "pompiers": "911"},
    "Cap-Vert": {"drapeau": "🇨🇻", "police": "132", "ambulance": "130", "pompiers": "131"},
    "Chili": {"drapeau": "🇨🇱", "police": "133", "ambulance": "131", "pompiers": "132"},
    "Chine": {"drapeau": "🇨🇳", "police": "110", "ambulance": "120", "pompiers": "119"},
    "Chypre": {"drapeau": "🇨🇾", "police": "112", "ambulance": "112", "pompiers": "112"},
    "Colombie": {"drapeau": "🇨🇴", "police": "123", "ambulance": "123", "pompiers": "123"},
    "Comores": {"drapeau": "🇰🇲", "police": "17", "ambulance": "7720373", "pompiers": "18"},
    "Corée du Sud": {"drapeau": "🇰🇷", "police": "112", "ambulance": "119", "pompiers": "119"},
    "Costa Rica": {"drapeau": "🇨🇷", "police": "911", "ambulance": "911", "pompiers": "911"},
    "Côte d'Ivoire": {"drapeau": "🇨🇮", "police": "170", "ambulance": "185", "pompiers": "180"},
    "Croatie": {"drapeau": "🇭🇷", "police": "192", "ambulance": "194", "pompiers": "193"},
    "Cuba": {"drapeau": "🇨🇺", "police": "106", "ambulance": "104", "pompiers": "105"},
    "Curaçao": {"drapeau": "🇨🇼", "police": "911", "ambulance": "912", "pompiers": "911"},
    "Danemark": {"drapeau": "🇩🇰", "police": "112", "ambulance": "112", "pompiers": "112"},
    "Djibouti": {"drapeau": "🇩🇯", "police": "17", "ambulance": "19", "pompiers": "18"},
    "Dominique": {"drapeau": "🇩🇲", "police": "999", "ambulance": "999", "pompiers": "999"},
    "Égypte": {"drapeau": "🇪🇬", "police": "122", "ambulance": "123", "pompiers": "180"},
    "Émirats arabes unis": {"drapeau": "🇦🇪", "police": "999", "ambulance": "998", "pompiers": "997"},
    "Équateur": {"drapeau": "🇪🇨", "police": "911", "ambulance": "911", "pompiers": "911"},
    "Érythrée": {"drapeau": "🇪🇷", "police": "113", "ambulance": "114", "pompiers": "116"},
    "Espagne": {"drapeau": "🇪🇸", "police": "112", "ambulance": "112", "pompiers": "112"},
    "Estonie": {"drapeau": "🇪🇪", "police": "112", "ambulance": "112", "pompiers": "112"},
    "Eswatini": {"drapeau": "🇸🇿", "police": "999", "ambulance": "977", "pompiers": "933"},
    "États-Unis": {"drapeau": "🇺🇸", "police": "911", "ambulance": "911", "pompiers": "911"},
    "Éthiopie": {"drapeau": "🇪🇹", "police": "991", "ambulance": "907", "pompiers": "939"},
    "Fidji": {"drapeau": "🇫🇯", "police": "911", "ambulance": "911", "pompiers": "911"},
    "Finlande": {"drapeau": "🇫🇮", "police": "112", "ambulance": "112", "pompiers": "112"},
    "France": {"drapeau": "🇫🇷", "police": "17", "ambulance": "15", "pompiers": "18"},
    "Gabon": {"drapeau": "🇬🇦", "police": "1730", "ambulance": "1300", "pompiers": "18"},
    "Gambie": {"drapeau": "🇬🇲", "police": "117", "ambulance": "116", "pompiers": "118"},
    "Géorgie": {"drapeau": "🇬🇪", "police": "112", "ambulance": "112", "pompiers": "112"},
    "Ghana": {
        "drapeau": "🇬🇭", "police": "191", "ambulance": "193", "pompiers": "192",
        "Ho Teaching Hospital": "+233 20 851 5689",
        "Korle Bu Teaching Hospital": "+233 302 739510",
        "Tamale Teaching Hospital": "+233 372 000180"
    },
    "Gibraltar": {"drapeau": "🇬🇮", "police": "199", "ambulance": "190", "pompiers": "190"},
    "Grèce": {"drapeau": "🇬🇷", "police": "100", "ambulance": "166", "pompiers": "199"},
    "Grenade": {"drapeau": "🇬🇩", "police": "911", "ambulance": "911", "pompiers": "911"},
    "Groenland": {"drapeau": "🇬🇱", "police": "112", "ambulance": "112", "pompiers": "112"},
    "Guadeloupe": {"drapeau": "🇬🇵", "police": "112", "ambulance": "15", "pompiers": "18"},
    "Guam": {"drapeau": "🇬🇺", "police": "911", "ambulance": "911", "pompiers": "911"},
    "Guatemala": {"drapeau": "🇬🇹", "police": "110", "ambulance": "128", "pompiers": "122"},
    "Guinée": {"drapeau": "🇬🇳", "police": "117", "ambulance": "18", "pompiers": "442020"},
    "Guinée équatoriale": {"drapeau": "🇬🇶", "police": "114", "ambulance": "115", "pompiers": "112"},
    "Guinée-Bissau": {"drapeau": "🇬🇼", "police": "117", "ambulance": "119", "pompiers": "118"},
    "Guyana": {"drapeau": "🇬🇾", "police": "911", "ambulance": "913", "pompiers": "912"},
    "Guyane française": {"drapeau": "🇬🇫", "police": "17", "ambulance": "15", "pompiers": "18"},
    "Haïti": {"drapeau": "🇭🇹", "police": "114", "ambulance": "116", "pompiers": "115"},
    "Honduras": {"drapeau": "🇭🇳", "police": "911", "ambulance": "195", "pompiers": "198"},
    "Hong Kong": {"drapeau": "🇭🇰", "police": "999", "ambulance": "999", "pompiers": "999"},
    "Hongrie": {"drapeau": "🇭🇺", "police": "107", "ambulance": "104", "pompiers": "105"},
    "Île de Man": {"drapeau": "🇮🇲", "police": "999", "ambulance": "999", "pompiers": "999"},
    "Îles Caïmans": {"drapeau": "🇰🇾", "police": "911", "ambulance": "911", "pompiers": "911"},
    "Îles Cook": {"drapeau": "🇨🇰", "police": "999", "ambulance": "998", "pompiers": "996"},
    "Îles Féroé": {"drapeau": "🇫🇴", "police": "112", "ambulance": "112", "pompiers": "112"},
    "Îles Malouines": {"drapeau": "🇫🇰", "police": "112", "ambulance": "112", "pompiers": "112"},
    "Îles Marshall": {"drapeau": "🇲🇭", "police": "911", "ambulance": "911", "pompiers": "911"},
    "Îles Salomon": {"drapeau": "🇸🇧", "police": "999", "ambulance": "999", "pompiers": "999"},
    "Îles Vierges britanniques": {"drapeau": "🇻🇬", "police": "999", "ambulance": "999", "pompiers": "999"},
    "Îles Vierges des États-Unis": {"drapeau": "🇻🇮", "police": "911", "ambulance": "911", "pompiers": "911"},
    "Inde": {"drapeau": "🇮🇳", "police": "112", "ambulance": "112", "pompiers": "112"},
    "Indonésie": {"drapeau": "🇮🇩", "police": "110", "ambulance": "118", "pompiers": "113"},
    "Irak": {"drapeau": "🇮🇶", "police": "104", "ambulance": "122", "pompiers": "115"},
    "Iran": {"drapeau": "🇮🇷", "police": "110", "ambulance": "115", "pompiers": "125"},
    "Irlande": {"drapeau": "🇮🇪", "police": "112", "ambulance": "112", "pompiers": "112"},
    "Islande": {"drapeau": "🇮🇸", "police": "112", "ambulance": "112", "pompiers": "112"},
    "Israël": {"drapeau": "🇮🇱", "police": "100", "ambulance": "101", "pompiers": "102"},
    "Italie": {"drapeau": "🇮🇹", "police": "112", "ambulance": "112", "pompiers": "112"},
    "Jamaïque": {"drapeau": "🇯🇲", "police": "119", "ambulance": "110", "pompiers": "110"},
    "Japon": {"drapeau": "🇯🇵", "police": "110", "ambulance": "119", "pompiers": "119"},
    "Jordanie": {"drapeau": "🇯🇴", "police": "911", "ambulance": "911", "pompiers": "911"},
    "Kazakhstan": {"drapeau": "🇰🇿", "police": "102", "ambulance": "103", "pompiers": "101"},
    "Kenya": {"drapeau": "🇰🇪", "police": "999", "ambulance": "999", "pompiers": "999"},
    "Kirghizistan": {"drapeau": "🇰🇬", "police": "102", "ambulance": "103", "pompiers": "101"},
    "Kiribati": {"drapeau": "🇰🇮", "police": "992", "ambulance": "994", "pompiers": "993"},
    "Koweït": {"drapeau": "🇰🇼", "police": "112", "ambulance": "112", "pompiers": "112"},
    "Laos": {"drapeau": "🇱🇦", "police": "191", "ambulance": "195", "pompiers": "190"},
    "Lesotho": {"drapeau": "🇱🇸", "police": "123", "ambulance": "121", "pompiers": "122"},
    "Lettonie": {"drapeau": "🇱🇻", "police": "112", "ambulance": "112", "pompiers": "112"},
    "Liban": {"drapeau": "🇱🇧", "police": "112", "ambulance": "140", "pompiers": "175"},
    "Libéria": {"drapeau": "🇱🇷", "police": "911", "ambulance": "911", "pompiers": "911"},
    "Libye": {"drapeau": "🇱🇾", "police": "1515", "ambulance": "193", "pompiers": "1515"},
    "Liechtenstein": {"drapeau": "🇱🇮", "police": "117", "ambulance": "144", "pompiers": "118"},
    "Lituanie": {"drapeau": "🇱🇹", "police": "112", "ambulance": "112", "pompiers": "112"},
    "Luxembourg": {"drapeau": "🇱🇺", "police": "113", "ambulance": "112", "pompiers": "112"},
    "Macédoine du Nord": {"drapeau": "🇲🇰", "police": "192", "ambulance": "194", "pompiers": "193"},
    "Madagascar": {"drapeau": "🇲🇬", "police": "117", "ambulance": "124", "pompiers": "118"},
    "Malaisie": {"drapeau": "🇲🇾", "police": "999", "ambulance": "999", "pompiers": "999"},
    "Malawi": {"drapeau": "🇲🇼", "police": "997", "ambulance": "998", "pompiers": "999"},
    "Maldives": {"drapeau": "🇲🇻", "police": "119", "ambulance": "102", "pompiers": "118"},
    "Mali": {"drapeau": "🇲🇱", "police": "17", "ambulance": "15", "pompiers": "18"},
    "Malte": {"drapeau": "🇲🇹", "police": "112", "ambulance": "112", "pompiers": "112"},
    "Maroc": {"drapeau": "🇲🇦", "police": "19", "ambulance": "15", "pompiers": "15"},
    "Martinique": {"drapeau": "🇲🇶", "police": "17", "ambulance": "15", "pompiers": "18"},
    "Maurice": {"drapeau": "🇲🇺", "police": "999", "ambulance": "114", "pompiers": "115"},
    "Mauritanie": {"drapeau": "🇲🇷", "police": "117", "ambulance": "101", "pompiers": "118"},
    "Mayotte": {"drapeau": "🇾🇹", "police": "17", "ambulance": "15", "pompiers": "18"},
    "Mexique": {"drapeau": "🇲🇽", "police": "911", "ambulance": "911", "pompiers": "911"},
    "Micronésie": {"drapeau": "🇫🇲", "police": "911", "ambulance": "911", "pompiers": "911"},
    "Moldavie": {"drapeau": "🇲🇩", "police": "112", "ambulance": "112", "pompiers": "112"},
    "Monaco": {"drapeau": "🇲🇨", "police": "17", "ambulance": "18", "pompiers": "18"},
    "Mongolie": {"drapeau": "🇲🇳", "police": "102", "ambulance": "103", "pompiers": "101"},
    "Monténégro": {"drapeau": "🇲🇪", "police": "122", "ambulance": "124", "pompiers": "123"},
    "Montserrat": {"drapeau": "🇲🇸", "police": "911", "ambulance": "911", "pompiers": "911"},
    "Mozambique": {"drapeau": "🇲🇿", "police": "112", "ambulance": "117", "pompiers": "198"},
    "Namibie": {"drapeau": "🇳🇦", "police": "10111", "ambulance": "211111", "pompiers": "211111"},
    "Nauru": {"drapeau": "🇳🇷", "police": "110", "ambulance": "111", "pompiers": "112"},
    "Népal": {"drapeau": "🇳🇵", "police": "100", "ambulance": "102", "pompiers": "101"},
    "Nicaragua": {"drapeau": "🇳🇮", "police": "118", "ambulance": "128", "pompiers": "115"},
    "Niger": {"drapeau": "🇳🇪", "police": "17", "ambulance": "15", "pompiers": "18"},
    "Nigéria": {"drapeau": "🇳🇬", "police": "112", "ambulance": "112", "pompiers": "112"},
    "Niue": {"drapeau": "🇳🇺", "police": "999", "ambulance": "999", "pompiers": "999"},
    "Norvège": {"drapeau": "🇳🇴", "police": "112", "ambulance": "113", "pompiers": "110"},
    "Nouvelle-Calédonie": {"drapeau": "🇳🇨", "police": "17", "ambulance": "15", "pompiers": "18"},
    "Nouvelle-Zélande": {"drapeau": "🇳🇿", "police": "111", "ambulance": "111", "pompiers": "111"},
    "Oman": {"drapeau": "🇴🇲", "police": "9999", "ambulance": "9999", "pompiers": "9999"},
    "Ouganda": {"drapeau": "🇺🇬", "police": "999", "ambulance": "911", "pompiers": "999"},
    "Ouzbékistan": {"drapeau": "🇺🇿", "police": "102", "ambulance": "103", "pompiers": "101"},
    "Pakistan": {"drapeau": "🇵🇰", "police": "15", "ambulance": "1122", "pompiers": "16"},
    "Palaos": {"drapeau": "🇵🇼", "police": "911", "ambulance": "911", "pompiers": "911"},
    "Palestine": {"drapeau": "🇵🇸", "police": "100", "ambulance": "101", "pompiers": "102"},
    "Panama": {"drapeau": "🇵🇦", "police": "104", "ambulance": "911", "pompiers": "103"},
    "Papouasie-Nouvelle-Guinée": {"drapeau": "🇵🇬", "police": "112", "ambulance": "111", "pompiers": "110"},
    "Paraguay": {"drapeau": "🇵🇾", "police": "911", "ambulance": "141", "pompiers": "132"},
    "Pays-Bas": {"drapeau": "🇳🇱", "police": "112", "ambulance": "112", "pompiers": "112"},
    "Pérou": {"drapeau": "🇵🇪", "police": "105", "ambulance": "106", "pompiers": "116"},
    "Philippines": {"drapeau": "🇵🇭", "police": "911", "ambulance": "911", "pompiers": "911"},
    "Pologne": {"drapeau": "🇵🇱", "police": "112", "ambulance": "112", "pompiers": "112"},
    "Polynésie française": {"drapeau": "🇵🇫", "police": "17", "ambulance": "15", "pompiers": "18"},
    "Porto Rico": {"drapeau": "🇵🇷", "police": "911", "ambulance": "911", "pompiers": "911"},
    "Portugal": {"drapeau": "🇵🇹", "police": "112", "ambulance": "112", "pompiers": "112"},
    "Qatar": {"drapeau": "🇶🇦", "police": "999", "ambulance": "999", "pompiers": "999"},
    "République centrafricaine": {"drapeau": "🇨🇫", "police": "117", "ambulance": "1220", "pompiers": "118"},
    "République démocratique du Congo": {"drapeau": "🇨🇩", "police": "112", "ambulance": "112", "pompiers": "118"},
    "République dominicaine": {"drapeau": "🇩🇴", "police": "911", "ambulance": "911", "pompiers": "911"},
    "République du Congo": {"drapeau": "🇨🇬", "police": "117", "ambulance": "118", "pompiers": "118"},
    "République tchèque": {"drapeau": "🇨🇿", "police": "112", "ambulance": "112", "pompiers": "112"},
    "Réunion": {"drapeau": "🇷🇪", "police": "17", "ambulance": "15", "pompiers": "18"},
    "Roumanie": {"drapeau": "🇷🇴", "police": "112", "ambulance": "112", "pompiers": "112"},
    "Royaume-Uni": {"drapeau": "🇬🇧", "police": "999", "ambulance": "999", "pompiers": "999"},
    "Russie": {"drapeau": "🇷🇺", "police": "102", "ambulance": "103", "pompiers": "101"},
    "Rwanda": {"drapeau": "🇷🇼", "police": "112", "ambulance": "912", "pompiers": "111"},
    "Saint-Christophe-et-Niévès": {"drapeau": "🇰🇳", "police": "911", "ambulance": "911", "pompiers": "911"},
    "Saint-Marin": {"drapeau": "🇸🇲", "police": "112", "ambulance": "112", "pompiers": "112"},
    "Saint-Martin": {"drapeau": "🇲🇫", "police": "17", "ambulance": "15", "pompiers": "18"},
    "Saint-Pierre-et-Miquelon": {"drapeau": "🇵🇲", "police": "17", "ambulance": "15", "pompiers": "18"},
    "Saint-Vincent-et-les-Grenadines": {"drapeau": "🇻🇨", "police": "999", "ambulance": "999", "pompiers": "999"},
    "Sainte-Hélène": {"drapeau": "🇸🇭", "police": "999", "ambulance": "999", "pompiers": "999"},
    "Sainte-Lucie": {"drapeau": "🇱🇨", "police": "999", "ambulance": "911", "pompiers": "911"},
    "Samoa": {"drapeau": "🇼🇸", "police": "995", "ambulance": "996", "pompiers": "994"},
    "Samoa américaines": {"drapeau": "🇦🇸", "police": "911", "ambulance": "911", "pompiers": "911"},
    "Sao Tomé-et-Principe": {"drapeau": "🇸🇹", "police": "222222", "ambulance": "112", "pompiers": "112"},
    "Sénégal": {"drapeau": "🇸🇳", "police": "17", "ambulance": "15", "pompiers": "18"},
    "Serbie": {"drapeau": "🇷🇸", "police": "192", "ambulance": "194", "pompiers": "193"},
    "Seychelles": {"drapeau": "🇸🇨", "police": "999", "ambulance": "151", "pompiers": "999"},
    "Sierra Leone": {"drapeau": "🇸🇱", "police": "999", "ambulance": "999", "pompiers": "019"},
    "Singapour": {"drapeau": "🇸🇬", "police": "999", "ambulance": "995", "pompiers": "995"},
    "Slovaquie": {"drapeau": "🇸🇰", "police": "112", "ambulance": "112", "pompiers": "112"},
    "Slovénie": {"drapeau": "🇸🇮", "police": "113", "ambulance": "112", "pompiers": "112"},
    "Somalie": {"drapeau": "🇸🇴", "police": "888", "ambulance": "999", "pompiers": "555"},
    "Soudan": {"drapeau": "🇸🇩", "police": "999", "ambulance": "999", "pompiers": "999"},
    "Soudan du Sud": {"drapeau": "🇸🇸", "police": "777", "ambulance": "999", "pompiers": "999"},
    "Sri Lanka": {"drapeau": "🇱🇰", "police": "119", "ambulance": "110", "pompiers": "110"},
    "Suède": {"drapeau": "🇸🇪", "police": "112", "ambulance": "112", "pompiers": "112"},
    "Suisse": {"drapeau": "🇨🇭", "police": "117", "ambulance": "144", "pompiers": "118"},
    "Suriname": {"drapeau": "🇸🇷", "police": "115", "ambulance": "113", "pompiers": "110"},
    "Syrie": {"drapeau": "🇸🇾", "police": "112", "ambulance": "110", "pompiers": "113"},
    "Tadjikistan": {"drapeau": "🇹🇯", "police": "102", "ambulance": "103", "pompiers": "101"},
    "Taïwan": {"drapeau": "🇹🇼", "police": "110", "ambulance": "119", "pompiers": "119"},
    "Tanzanie": {"drapeau": "🇹🇿", "police": "112", "ambulance": "114", "pompiers": "115"},
    "Tchad": {"drapeau": "🇹🇩", "police": "17", "ambulance": "22514242", "pompiers": "18"},
    "Thaïlande": {"drapeau": "🇹🇭", "police": "191", "ambulance": "1669", "pompiers": "199"},
    "Timor oriental": {"drapeau": "🇹🇱", "police": "112", "ambulance": "110", "pompiers": "115"},
    "Togo": {
        "drapeau": "🇹🇬", "police": "117", "ambulance": "8209", "pompiers": "118",
        "CHU Campus": "22 25 77 68",
        "CHU Sylvanus-Olympio": "22 21 25 01",
        "CMS Vidosa": "22 62 81 68",
        "CMS Gratia": "22 25 37 60",
        "CMS Shalom": "22 46 07 50",
        "CMS Sacré-Cœur Junior": "23 21 55 25",
        "CMS Sœur Pura Pagani": "23 35 97 94",
        "CMS Sainte-Marie-Madeleine": "22 51 00 66",
        "CMS Jireh": "22 38 94 88",
        "USP Agome-Yoh": "24 41 00 81"
    },
    "Tonga": {"drapeau": "🇹🇴", "police": "922", "ambulance": "933", "pompiers": "999"},
    "Trinité-et-Tobago": {"drapeau": "🇹🇹", "police": "999", "ambulance": "811", "pompiers": "990"},
    "Tunisie": {"drapeau": "🇹🇳", "police": "197", "ambulance": "190", "pompiers": "198"},
    "Turkménistan": {"drapeau": "🇹🇲", "police": "102", "ambulance": "103", "pompiers": "101"},
    "Turquie": {"drapeau": "🇹🇷", "police": "112", "ambulance": "112", "pompiers": "112"},
    "Tuvalu": {"drapeau": "🇹🇻", "police": "911", "ambulance": "911", "pompiers": "911"},
    "Ukraine": {"drapeau": "🇺🇦", "police": "112", "ambulance": "112", "pompiers": "112"},
    "Uruguay": {"drapeau": "🇺🇾", "police": "911", "ambulance": "105", "pompiers": "104"},
    "Vanuatu": {"drapeau": "🇻🇺", "police": "111", "ambulance": "112", "pompiers": "113"},
    "Vatican": {"drapeau": "🇻🇦", "police": "112", "ambulance": "112", "pompiers": "112"},
    "Venezuela": {"drapeau": "🇻🇪", "police": "911", "ambulance": "911", "pompiers": "911"},
    "Viêt Nam": {"drapeau": "🇻🇳", "police": "113", "ambulance": "115", "pompiers": "114"},
    "Yémen": {"drapeau": "🇾🇪", "police": "194", "ambulance": "191", "pompiers": "191"},
    "Zambie": {"drapeau": "🇿🇲", "police": "999", "ambulance": "992", "pompiers": "993"},
    "Zimbabwe": {"drapeau": "🇿🇼", "police": "995", "ambulance": "994", "pompiers": "993"}
}


# ============================================================
# CRÉATION D'UNE LIGNE DE NUMÉRO
# ============================================================
def creer_ligne_numero(page, icone, titre, numero, couleur_icone):

    async def appeler(e=None):
        numero_telephone = "".join(str(numero).split())

        try:
            await ft.UrlLauncher().launch_url(
                f"tel:{numero_telephone}"
            )
        except Exception:
            page.show_dialog(
                ft.AlertDialog(
                    modal=True,
                    title=ft.Text("Appel impossible"),
                    content=ft.Text(
                        "Impossible d'ouvrir l'application téléphone."
                    ),
                    actions=[
                        ft.TextButton(
                            "OK",
                            on_click=lambda e: page.pop_dialog()
                        )
                    ]
                )
            )

    async def copier(e=None):
        try:
            await ft.Clipboard().set(str(numero))

            page.show_dialog(
                ft.AlertDialog(
                    modal=True,
                    title=ft.Text("Copié"),
                    content=ft.Text(f"{titre} : {numero} copié."),
                    actions=[
                        ft.TextButton(
                            "OK",
                            on_click=lambda e: page.pop_dialog()
                        )
                    ]
                )
            )
        except Exception:
            page.show_dialog(
                ft.AlertDialog(
                    modal=True,
                    title=ft.Text("Copie impossible"),
                    content=ft.Text("Le numéro n'a pas pu être copié."),
                    actions=[
                        ft.TextButton(
                            "OK",
                            on_click=lambda e: page.pop_dialog()
                        )
                    ]
                )
            )

    def fermer_et(action):
        async def handler(e):
            page.pop_dialog()
            await action()
        return handler

    return ft.Row(
        controls=[
            ft.Row(
                controls=[
                    ft.Container(
                        content=ft.Icon(
                            icone,
                            size=16,
                            color=couleur_icone
                        ),
                        bgcolor=ft.Colors.with_opacity(
                            0.1,
                            couleur_icone
                        ),
                        padding=8,
                        border_radius=8,
                        animate=ft.Animation(
                            150,
                            ft.AnimationCurve.EASE_OUT
                        )
                    ),
                    ft.Text(
                        titre,
                        size=14,
                        weight=ft.FontWeight.BOLD,
                        color=(
                            ft.Colors.WHITE
                            if page.theme_mode == ft.ThemeMode.DARK
                            else ft.Colors.BLACK
                        )
                    )
                ],
                spacing=10
            ),
            ft.Row(
                controls=[
                    ft.Text(
                        str(numero),
                        size=14,
                        weight=ft.FontWeight.BOLD,
                        color=(
                            ft.Colors.WHITE
                            if page.theme_mode == ft.ThemeMode.DARK
                            else ft.Colors.BLACK
                        )
                    ),
                    ft.IconButton(
                        icon=ft.Icons.PHONE,
                        icon_size=18,
                        icon_color=couleur_icone,
                        tooltip="Appeler",
                        on_click=appeler
                    ),
                    ft.IconButton(
                        icon=ft.Icons.COPY,
                        icon_size=18,
                        icon_color=couleur_icone,
                        tooltip="Copier le numéro",
                        on_click=copier
                    )
                ],
                spacing=4
            )
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
    )


# ============================================================
# CRÉATION D'UNE CARTE DE PAYS
# ============================================================
def creer_carte_pays(page, pays, numeros):

    ligne_principal = [
        creer_ligne_numero(
            page,
            ft.Icons.LOCAL_POLICE,
            "Police",
            numeros.get("police", "N/A"),
            ft.Colors.BLUE_400
        ),
        creer_ligne_numero(
            page,
            ft.Icons.LOCAL_HOSPITAL,
            "Ambulance",
            numeros.get("ambulance", "N/A"),
            ft.Colors.RED_400
        ),
        creer_ligne_numero(
            page,
            ft.Icons.LOCAL_FIRE_DEPARTMENT,
            "Pompiers",
            numeros.get("pompiers", "N/A"),
            ft.Colors.ORANGE_400
        )
    ]

    extras = {
        cle: valeur
        for cle, valeur in numeros.items()
        if cle not in (
            "drapeau",
            "police",
            "ambulance",
            "pompiers"
        )
    }

    details_supplementaires = ft.Column(
        controls=[
            creer_ligne_numero(
                page,
                ft.Icons.LOCAL_HOSPITAL,
                cle,
                valeur,
                ft.Colors.TEAL_300
            )
            for cle, valeur in extras.items()
        ],
        visible=False,
        spacing=8
    )

    icone_fleche = ft.Icon(
        ft.Icons.KEYBOARD_ARROW_DOWN,
        size=18,
        color=ft.Colors.CYAN_400,
        animate_rotation=200
    )

    texte_bouton = ft.Text(
        f"Voir les {len(extras)} services supplémentaires",
        size=12,
        weight=ft.FontWeight.W_600,
        color=ft.Colors.CYAN_400
    )

    def toggle(e):
        details_supplementaires.visible = (
            not details_supplementaires.visible
        )

        if details_supplementaires.visible:
            texte_bouton.value = (
                f"Masquer les {len(extras)} services supplémentaires"
            )
            icone_fleche.rotate = 3.14159
        else:
            texte_bouton.value = (
                f"Voir les {len(extras)} services supplémentaires"
            )
            icone_fleche.rotate = 0

        texte_bouton.update()
        icone_fleche.update()
        details_supplementaires.update()

    contenu_carte = [
        ft.Row(
            controls=[
                ft.Text(
                    numeros.get("drapeau", "🌍"),
                    size=32
                ),
                ft.Text(
                    pays,
                    size=20,
                    weight=ft.FontWeight.BOLD,
                    color=(
                        ft.Colors.WHITE
                        if page.theme_mode == ft.ThemeMode.DARK
                        else ft.Colors.BLACK
                    )
                )
            ],
            spacing=12
        ),
        ft.Divider(
            height=20,
            color=(
                ft.Colors.WHITE_12
                if page.theme_mode == ft.ThemeMode.DARK
                else "#DDDDDD"
            )
        ),
        ft.Column(
            controls=ligne_principal,
            spacing=10
        )
    ]

    if extras:
        bouton_plus = ft.Container(
            content=ft.Row(
                controls=[
                    texte_bouton,
                    icone_fleche
                ],
                alignment=ft.MainAxisAlignment.CENTER,
                spacing=4
            ),
            on_click=toggle,
            padding=ft.Padding.only(
                top=12,
                bottom=4
            )
        )

        contenu_carte.extend(
            [
                bouton_plus,
                details_supplementaires
            ]
        )

    return ft.Container(
        content=ft.Column(
            controls=contenu_carte,
            spacing=8
        ),
        bgcolor=(
            "#1E1E1E"
            if page.theme_mode == ft.ThemeMode.DARK
            else "#FFFFFF"
        ),
        padding=16,
        border_radius=16,
        border=ft.Border.all(
            1,
            (
                "#3A3A3A"
                if page.theme_mode == ft.ThemeMode.DARK
                else "#DDDDDD"
            )
        ),
        shadow=None
    )


# ============================================================
# FONCTION PRINCIPALE
# ============================================================
async def main(page: ft.Page):

    page.title = "Important Numbers"
    page.padding = 0
    page.spacing = 0

    # ========================================================
    # STOCKAGE PERSISTANT DES PRÉFÉRENCES
    # ========================================================
    # Les préférences sont conservées sur l'appareil.
    preferences = ft.SharedPreferences()

    theme_enregistre = await preferences.get(
        "important_numbers.theme_mode"
    )
    pays_enregistre = await preferences.get(
        "important_numbers.pays_par_defaut"
    )

    theme_par_defaut = (
        theme_enregistre
        if theme_enregistre in ("Clair", "Sombre")
        else "Clair"
    )

    pays_par_defaut = (
        pays_enregistre
        if pays_enregistre in base_de_donner_pays
        else "Togo"
    )

    page.theme_mode = (
        ft.ThemeMode.DARK
        if theme_par_defaut == "Sombre"
        else ft.ThemeMode.LIGHT
    )

    page.bgcolor = (
        "#121212"
        if page.theme_mode == ft.ThemeMode.DARK
        else ft.Colors.WHITE
    )

    # ========================================================
    # VARIABLES
    # ========================================================
    NOMBRE_AFFICHER = 40
    NOMBRE_PRECHARGES = 20
    PAS_CHARGEMENT = 20

    pays_liste = [pays_par_defaut] + [
        pays
        for pays in base_de_donner_pays.keys()
        if pays != pays_par_defaut
    ]

    index_debut = 0
    index_fin = 0
    mode_recherche = False
    prechargement_en_cours = False
    zone_chargement_bloquee = False
    cartes_prechargees = {}

    # ========================================================
    # THÈME
    # ========================================================
    en_tete = ft.Text(
        "number",
        size=32,
        weight=ft.FontWeight.BOLD
    )

    sous_titre = ft.Text(
        "Trouver rapidement les numéros de secours",
        size=15
    )

    def appliquer_theme():
        if page.theme_mode == ft.ThemeMode.DARK:
            page.bgcolor = "#121212"
            en_tete.color = ft.Colors.WHITE
            sous_titre.color = ft.Colors.GREY_400
        else:
            page.bgcolor = ft.Colors.WHITE
            en_tete.color = ft.Colors.BLACK
            sous_titre.color = ft.Colors.GREY_700

    # ========================================================
    # LISTE DES RÉSULTATS
    # ========================================================
    liste_resultat = ft.ListView(
        spacing=12,
        padding=ft.Padding.only(bottom=16), 
        scroll=ft.ScrollMode.AUTO,
        expand=True
    )

    # ========================================================
    # PRÉCHARGEMENT DES CARTES
    # ========================================================
    async def precharger_cartes():
        nonlocal prechargement_en_cours

        if prechargement_en_cours or mode_recherche:
            return

        prechargement_en_cours = True

        try:
            debut = index_fin
            fin = min(
                debut + NOMBRE_PRECHARGES,
                len(pays_liste)
            )

            for index in range(debut, fin):
                pays = pays_liste[index]

                if pays not in cartes_prechargees:
                    cartes_prechargees[pays] = creer_carte_pays(
                        page,
                        pays,
                        base_de_donner_pays[pays]
                    )

                await asyncio.sleep(0)

        finally:
            prechargement_en_cours = False

    # ========================================================
    # CHARGEMENT D'UNE FENÊTRE DE PAYS
    # ========================================================
    def charger_fenetre(debut, fin):
        nonlocal index_debut, index_fin
        nonlocal zone_chargement_bloquee

        index_debut = max(0, debut)
        index_fin = min(len(pays_liste), fin)

        liste_resultat.controls.clear()

        for index in range(index_debut, index_fin):
            pays = pays_liste[index]

            carte = cartes_prechargees.pop(pays, None)

            if carte is None:
                carte = creer_carte_pays(
                    page,
                    pays,
                    base_de_donner_pays[pays]
                )

            liste_resultat.controls.append(carte)

        zone_chargement_bloquee = False

        page.update()
        if not mode_recherche and index_fin<len(pays_liste):
            page.run_task(precharger_cartes)

    # ========================================================
    # CHARGEMENT PRODRESSIF DES PAYS
    # ========================================================
    def charger_suivants():
        nonlocal index_fin
        nonlocal zone_chargement_bloquee

        if mode_recherche or zone_chargement_bloquee:
            return
        #Bloquer les deplacement multiples.
        zone_chargement_bloquee=True 

        debut=index_fin
        fin=min(
            debut+PAS_CHARGEMENT,
            len(pays_liste)
        )
        #ajouter les pays suivants sans supprimer les anciens
        for index in range(debut, fin):
            pays=pays_liste[index]

            #recuperer la carte prechargée si disponible.
            carte=cartes_prechargees.pop(pays,None)

            if carte is None:
               carte=creer_carte_pays(
                    page,
                    pays,
                    base_de_donner_pays[pays]
            )
            #ajouter la fin de la liste
            liste_resultat.controls.append(carte)

        index_fin=fin

        page.update()

        #preparer le prochain groupe en arriere-plan
        if index_fin<len(pays_liste):
            page.run_task(precharger_cartes)

        #=====================================================
        #DETECTION DU DEFILEMENT
        #=====================================================
    def gerer_defilement(e):
        nonlocal zone_chargement_bloquee

        if mode_recherche:
            return

        if index_fin >= len(pays_liste):
            return

        distance_restante=(
            e.max_scroll_extent-e.pixels
        )
        #reactiver le chargement lorsqu'on s'eloigne du bas.
        if distance_restante> 1200:
            zone_chargement_bloquee=False 
            return

        #charger avant d'atteindre la toute fin.
        if(
            distance_restante<=900 
            and not zone_chargement_bloquee
        ):
            charger_suivants()

    liste_resultat.on_scroll=gerer_defilement


    # ========================================================
    # RECHERCHE
    # ========================================================
    def filtrer(e):
        nonlocal mode_recherche

        texte_recherche = enlever_accents(
            (e.control.value or "").lower().strip()
        )

        liste_resultat.controls.clear()

        if texte_recherche == "":
            cartes_prechargees.clear()
            mode_recherche = False
            charger_fenetre(
                0,
                min(
                    NOMBRE_AFFICHER,
                    len(pays_liste)
                )
            )
            return

        mode_recherche = True

        resultats = []

        for pays in pays_liste:
            nom_pays = enlever_accents(pays.lower())

            if texte_recherche in nom_pays:
                resultats.append(pays)

        for pays in resultats[:NOMBRE_AFFICHER]:
            liste_resultat.controls.append(
                creer_carte_pays(
                    page,
                    pays,
                    base_de_donner_pays[pays]
                )
            )

        page.update()

    champ_recherhe = ft.TextField(
        hint_text="Rechercher un pays...",
        prefix_icon=ft.Icons.SEARCH,
        border_radius=15,
        on_change=filtrer
    )

    # ========================================================
    # BARRE DU HAUT
    # ========================================================
    async def ouvrir_menu(e):
        await page.show_drawer()

    bouton_menu = ft.IconButton(
        icon=ft.Icons.MENU,
        icon_size=28,
        tooltip="Menu",
        on_click=ouvrir_menu
    )

    barre_du_haut = ft.Row(
        controls=[
            bouton_menu,
            ft.Text(
                "Important Numbers",
                size=20,
                weight=ft.FontWeight.BOLD
            )
        ],
        alignment=ft.MainAxisAlignment.START
    )

    # ========================================================
    # PAGE D'ACCUEIL
    # ========================================================
    def afficher_acceuil():
        page.clean()

        page.add(
            ft.SafeArea(
                expand=True,
                content=ft.Container(
                    expand=True,
                    padding=ft.Padding.symmetric(horizontal=16),
                    content=ft.Column(
                        controls=[
                            barre_du_haut,
                            ft.Container(height=10),
                            en_tete,
                            sous_titre,
                            ft.Container(height=10),
                            champ_recherhe,
                            ft.Container(height=10),
                            liste_resultat
                        ],
                        expand=True
                    )
                )
            )
        )

        charger_fenetre(
            0,
            min(
                NOMBRE_AFFICHER,
                len(pays_liste)
            )
        )

        page.drawer.selected_index = 0
        appliquer_theme()
        page.update()

    # ========================================================
    # PAGE « À PROPOS »
    # ========================================================
    def afficher_a_propos():
        page.show_dialog(
            ft.AlertDialog(
                modal=True,
                title=ft.Text("À propos"),
                content=ft.Text(
                    "Important Numbers\n\n"
                    "Cette application permet de retrouver "
                    "rapidement les numéros importants "
                    "et les services d'urgence selon le pays."
                ),
                actions=[
                    ft.TextButton(
                        "Fermer",
                        on_click=lambda e: page.pop_dialog()
                    )
                ]
            )
        )

    # ========================================================
    # PAGE « PARAMÈTRES »
    # ========================================================
    def afficher_parametres():
        choix_theme = ft.Dropdown(
            label="Mode",
            value=(
                "Sombre"
                if page.theme_mode == ft.ThemeMode.DARK
                else "Clair"
            ),
            options=[
                ft.DropdownOption("Clair"),
                ft.DropdownOption("Sombre")
            ]
        )

        choix_pays = ft.Dropdown(
            label="Pays par défaut",
            value=pays_par_defaut,
            options=[
                ft.DropdownOption(pays)
                for pays in base_de_donner_pays.keys()
            ]
        )

        # ====================================================
        # ENREGISTREMENT PERMANENT DES PARAMÈTRES
        # ====================================================
        async def sauvegarder(e):
            nonlocal pays_par_defaut

            theme_choisi = (
                choix_theme.value
                if choix_theme.value in ("Clair", "Sombre")
                else "Clair"
            )

            page.theme_mode = (
                ft.ThemeMode.DARK
                if theme_choisi == "Sombre"
                else ft.ThemeMode.LIGHT
            )

            # Sauvegarder le thème sur l'appareil.
            await preferences.set(
                "important_numbers.theme_mode",
                theme_choisi
            )

            # Sauvegarder le pays par défaut.
            if choix_pays.value in base_de_donner_pays:
                pays_par_defaut = choix_pays.value

                pays_liste[:] = [pays_par_defaut] + [
                    pays
                    for pays in base_de_donner_pays.keys()
                    if pays != pays_par_defaut
                ]

                cartes_prechargees.clear()

            await preferences.set(
                "important_numbers.pays_par_defaut",
                pays_par_defaut
            )

            page.pop_dialog()
            afficher_acceuil()

        page.show_dialog(
            ft.AlertDialog(
                modal=True,
                title=ft.Text("Paramètres"),
                content=ft.Column(
                    controls=[
                        choix_theme,
                        choix_pays
                    ],
                    tight=True
                ),
                actions=[
                    ft.TextButton(
                        "Annuler",
                        on_click=lambda e: page.pop_dialog()
                    ),
                    ft.TextButton(
                        "Enregistrer",
                        on_click=sauvegarder
                    )
                ]
            )
        )

    # ========================================================
    # CHANGEMENT DE MENU
    # ========================================================
    async def changer_menu(e):
        index = e.control.selected_index
        await page.close_drawer()

        if index == 0:
            afficher_acceuil()
        elif index == 1:
            afficher_a_propos()
        elif index == 2:
            afficher_parametres()

    # ========================================================
    # MENU LATÉRAL
    # ========================================================
    page.drawer = ft.NavigationDrawer(
        bgcolor="#121212",
        on_change=changer_menu,
        controls=[
            ft.Container(height=25),
            ft.NavigationDrawerDestination(
                label="Accueil",
                icon=ft.Icons.HOME_OUTLINED,
                selected_icon=ft.Icons.HOME
            ),
            ft.NavigationDrawerDestination(
                label="À propos",
                icon=ft.Icons.INFO_OUTLINED,
                selected_icon=ft.Icons.INFO
            ),
            ft.NavigationDrawerDestination(
                label="Paramètres",
                icon=ft.Icons.SETTINGS_OUTLINED,
                selected_icon=ft.Icons.SETTINGS
            ),
            ft.Divider(color=ft.Colors.GREY_700),
            ft.Container(expand=True),
            ft.Container(
                padding=ft.Padding.only(
                    left=20,
                    bottom=20
                ),
                content=ft.Text(
                    "Version 1.0.0",
                    color=ft.Colors.GREY_500,
                    size=13
                )
            )
        ]
    )

    # ========================================================
    # AFFICHAGE INITIAL
    # ========================================================
    afficher_acceuil()


# ============================================================
# LANCEMENT DE L'APPLICATION
# ============================================================
ft.run(main)