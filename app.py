import flet as ft
import unicodedata

def enlever_accents(texte):
    return''.join(
        c for c in unicodedata.normalize('NFD',texte)
        if unicodedata.category(c) !='Mn'
    )
# BASE DE DONNÉES DES NUMÉROS D'URGENCE
base_de_donner_pays = {
    "Afghanistan": {"police": "119", "ambulance": "102", "pompiers": "119"},
    "Afrique du Sud": {"police": "10111", "ambulance": "10177", "pompiers": "10177"},
    "Albanie": {"police": "129", "ambulance": "127", "pompiers": "128"},
    "Algérie": {"police": "1548", "ambulance": "14", "pompiers": "14"},
    "Allemagne": {"police": "110", "ambulance": "112", "pompiers": "112"},
    "Andorre": {"police": "110", "ambulance": "118", "pompiers": "118"},
    "Angola": {"police": "113", "ambulance": "112", "pompiers": "115"},
    "Anguilla": {"police": "911", "ambulance": "911", "pompiers": "911"},
    "Antigua-et-Barbuda": {"police": "911", "ambulance": "911", "pompiers": "911"},
    "Arabie saoudite": {"police": "999", "ambulance": "997", "pompiers": "998"},
    "Argentine": {"police": "911", "ambulance": "107", "pompiers": "100"},
    "Arménie": {"police": "102", "ambulance": "103", "pompiers": "101"},
    "Aruba": {"police": "911", "ambulance": "911", "pompiers": "911"},
    "Australie": {"police": "000", "ambulance": "000", "pompiers": "000"},
    "Autriche": {"police": "133", "ambulance": "144", "pompiers": "122"},
    "Azerbaïdjan": {"police": "102", "ambulance": "103", "pompiers": "101"},
    "Bahamas": {"police": "911", "ambulance": "911", "pompiers": "911"},
    "Bahreïn": {"police": "999", "ambulance": "999", "pompiers": "999"},
    "Bangladesh": {"police": "999", "ambulance": "999", "pompiers": "999"},
    "Barbade": {"police": "211", "ambulance": "511", "pompiers": "311"},
    "Belgique": {"police": "101", "ambulance": "112", "pompiers": "112"},
    "Belize": {"police": "911", "ambulance": "911", "pompiers": "911"},
    "Bénin": {"police": "117", "ambulance": "112", "pompiers": "118"},
    "Bermudes": {"police": "911", "ambulance": "911", "pompiers": "911"},
    "Biélorussie": {"police": "102", "ambulance": "103", "pompiers": "101"},
    "Birmanie (Myanmar)": {"police": "199", "ambulance": "192", "pompiers": "191"},
    "Bolivie": {"police": "110", "ambulance": "118", "pompiers": "119"},
    "Bosnie-Herzégovine": {"police": "122", "ambulance": "124", "pompiers": "123"},
    "Botswana": {"police": "999", "ambulance": "997", "pompiers": "998"},
    "Brésil": {"police": "190", "ambulance": "192", "pompiers": "193"},
    "Brunei": {"police": "993", "ambulance": "991", "pompiers": "995"},
    "Bulgarie": {"police": "112", "ambulance": "112", "pompiers": "112"},
    "Burkina Faso": {"police": "17", "ambulance": "112", "pompiers": "18"},
    "Burundi": {"police": "117", "ambulance": "112", "pompiers": "118"},
    "Cambodge": {"police": "117", "ambulance": "119", "pompiers": "118"},
    "Cameroun": {"police": "117", "ambulance": "119", "pompiers": "118"},
    "Canada": {"police": "911", "ambulance": "911", "pompiers": "911"},
    "Cap-Vert": {"police": "132", "ambulance": "130", "pompiers": "131"},
    "Chili": {"police": "133", "ambulance": "131", "pompiers": "132"},
    "Chine": {"police": "110", "ambulance": "120", "pompiers": "119"},
    "Chypre": {"police": "112", "ambulance": "112", "pompiers": "112"},
    "Colombie": {"police": "123", "ambulance": "123", "pompiers": "123"},
    "Comores": {"police": "17", "ambulance": "7720373", "pompiers": "18"},
    "Corée du Nord": {"police": "110", "ambulance": "119", "pompiers": "119"},
    "Corée du Sud": {"police": "112", "ambulance": "119", "pompiers": "119"},
    "Costa Rica": {"police": "911", "ambulance": "911", "pompiers": "911"},
    "Côte d'Ivoire": {"police": "170", "ambulance": "185", "pompiers": "180"},
    "Croatie": {"police": "192", "ambulance": "194", "pompiers": "193"},
    "Cuba": {"police": "106", "ambulance": "104", "pompiers": "105"},
    "Curaçao": {"police": "911", "ambulance": "912", "pompiers": "911"},
    "Danemark": {"police": "112", "ambulance": "112", "pompiers": "112"},
    "Djibouti": {"police": "17", "ambulance": "19", "pompiers": "18"},
    "Dominique": {"police": "999", "ambulance": "999", "pompiers": "999"},
    "Égypte": {"police": "122", "ambulance": "123", "pompiers": "180"},
    "Émirats arabes unis": {"police": "999", "ambulance": "998", "pompiers": "997"},
    "Équateur": {"police": "911", "ambulance": "911", "pompiers": "911"},
    "Érythrée": {"police": "113", "ambulance": "114", "pompiers": "116"},
    "Espagne": {"police": "112", "ambulance": "112", "pompiers": "112"},
    "Estonie": {"police": "112", "ambulance": "112", "pompiers": "112"},
    "Eswatini": {"police": "999", "ambulance": "977", "pompiers": "933"},
    "États-Unis": {"police": "911", "ambulance": "911", "pompiers": "911"},
    "Éthiopie": {"police": "991", "ambulance": "907", "pompiers": "939"},
    "Fidji": {"police": "911", "ambulance": "911", "pompiers": "911"},
    "Finlande": {"police": "112", "ambulance": "112", "pompiers": "112"},
    "France": {"police": "17", "ambulance": "15", "pompiers": "18"},
    "Gabon": {"police": "1730", "ambulance": "1300", "pompiers": "18"},
    "Gambie": {"police": "117", "ambulance": "116", "pompiers": "118"},
    "Géorgie": {"police": "112", "ambulance": "112", "pompiers": "112"},
    "Ghana": {"police": "191", "ambulance": "193", "pompiers": "192"},
    "Gibraltar": {"police": "199", "ambulance": "190", "pompiers": "190"},
    "Grèce": {"police": "100", "ambulance": "166", "pompiers": "199"},
    "Grenade": {"police": "911", "ambulance": "911", "pompiers": "911"},
    "Groenland": {"police": "112", "ambulance": "112", "pompiers": "112"},
    "Guadeloupe": {"police": "112", "ambulance": "15", "pompiers": "18"},
    "Guam": {"police": "911", "ambulance": "911", "pompiers": "911"},
    "Guatemala": {"police": "110", "ambulance": "128", "pompiers": "122"},
    "Guinée": {"police": "117", "ambulance": "18", "pompiers": "442020"},
    "Guinée équatoriale": {"police": "114", "ambulance": "115", "pompiers": "112"},
    "Guinée-Bissau": {"police": "117", "ambulance": "119", "pompiers": "118"},
    "Guyana": {"police": "911", "ambulance": "913", "pompiers": "912"},
    "Guyane française": {"police": "17", "ambulance": "15", "pompiers": "18"},
    "Haïti": {"police": "114", "ambulance": "116", "pompiers": "115"},
    "Honduras": {"police": "911", "ambulance": "195", "pompiers": "198"},
    "Hong Kong": {"police": "999", "ambulance": "999", "pompiers": "999"},
    "Hongrie": {"police": "107", "ambulance": "104", "pompiers": "105"},
    "Île de Man": {"police": "999", "ambulance": "999", "pompiers": "999"},
    "Îles Caïmans": {"police": "911", "ambulance": "911", "pompiers": "911"},
    "Îles Cook": {"police": "999", "ambulance": "998", "pompiers": "996"},
    "Îles Féroé": {"police": "112", "ambulance": "112", "pompiers": "112"},
    "Îles Malouines": {"police": "112", "ambulance": "112", "pompiers": "112"},
    "Îles Marshall": {"police": "911", "ambulance": "911", "pompiers": "911"},
    "Îles Salomon": {"police": "999", "ambulance": "999", "pompiers": "999"},
    "Îles Vierges britanniques": {"police": "999", "ambulance": "999", "pompiers": "999"},
    "Îles Vierges des États-Unis": {"police": "911", "ambulance": "911", "pompiers": "911"},
    "Inde": {"police": "112", "ambulance": "112", "pompiers": "112"},
    "Indonésie": {"police": "110", "ambulance": "118", "pompiers": "113"},
    "Irak": {"police": "104", "ambulance": "122", "pompiers": "115"},
    "Iran": {"police": "110", "ambulance": "115", "pompiers": "125"},
    "Irlande": {"police": "112", "ambulance": "112", "pompiers": "112"},
    "Islande": {"police": "112", "ambulance": "112", "pompiers": "112"},
    "Israël": {"police": "100", "ambulance": "101", "pompiers": "102"},
    "Italie": {"police": "112", "ambulance": "112", "pompiers": "112"},
    "Jamaïque": {"police": "119", "ambulance": "110", "pompiers": "110"},
    "Japon": {"police": "110", "ambulance": "119", "pompiers": "119"},
    "Jordanie": {"police": "911", "ambulance": "911", "pompiers": "911"},
    "Kazakhstan": {"police": "102", "ambulance": "103", "pompiers": "101"},
    "Kenya": {"police": "999", "ambulance": "999", "pompiers": "999"},
    "Kirghizistan": {"police": "102", "ambulance": "103", "pompiers": "101"},
    "Kiribati": {"police": "992", "ambulance": "994", "pompiers": "993"},
    "Koweït": {"police": "112", "ambulance": "112", "pompiers": "112"},
    "Laos": {"police": "191", "ambulance": "195", "pompiers": "190"},
    "Lesotho": {"police": "123", "ambulance": "121", "pompiers": "122"},
    "Lettonie": {"police": "112", "ambulance": "112", "pompiers": "112"},
    "Liban": {"police": "112", "ambulance": "140", "pompiers": "175"},
    "Libéria": {"police": "911", "ambulance": "911", "pompiers": "911"},
    "Libye": {"police": "1515", "ambulance": "193", "pompiers": "1515"},
    "Liechtenstein": {"police": "117", "ambulance": "144", "pompiers": "118"},
    "Lituanie": {"police": "112", "ambulance": "112", "pompiers": "112"},
    "Luxembourg": {"police": "113", "ambulance": "112", "pompiers": "112"},
    "Macédoine du Nord": {"police": "192", "ambulance": "194", "pompiers": "193"},
    "Madagascar": {"police": "117", "ambulance": "124", "pompiers": "118"},
    "Malaisie": {"police": "999", "ambulance": "999", "pompiers": "999"},
    "Malawi": {"police": "997", "ambulance": "998", "pompiers": "999"},
    "Maldives": {"police": "119", "ambulance": "102", "pompiers": "118"},
    "Mali": {"police": "17", "ambulance": "15", "pompiers": "18"},
    "Malte": {"police": "112", "ambulance": "112", "pompiers": "112"},
    "Maroc": {"police": "19", "ambulance": "15", "pompiers": "15"},
    "Martinique": {"police": "17", "ambulance": "15", "pompiers": "18"},
    "Maurice": {"police": "999", "ambulance": "114", "pompiers": "115"},
    "Mauritanie": {"police": "117", "ambulance": "101", "pompiers": "118"},
    "Mayotte": {"police": "17", "ambulance": "15", "pompiers": "18"},
    "Mexique": {"police": "911", "ambulance": "911", "pompiers": "911"},
    "Micronésie": {"police": "911", "ambulance": "911", "pompiers": "911"},
    "Moldavie": {"police": "112", "ambulance": "112", "pompiers": "112"},
    "Monaco": {"police": "17", "ambulance": "18", "pompiers": "18"},
    "Mongolie": {"police": "102", "ambulance": "103", "pompiers": "101"},
    "Monténégro": {"police": "122", "ambulance": "124", "pompiers": "123"},
    "Montserrat": {"police": "911", "ambulance": "911", "pompiers": "911"},
    "Mozambique": {"police": "112", "ambulance": "117", "pompiers": "198"},
    "Namibie": {"police": "10111", "ambulance": "211111", "pompiers": "211111"},
    "Nauru": {"police": "110", "ambulance": "111", "pompiers": "112"},
    "Népal": {"police": "100", "ambulance": "102", "pompiers": "101"},
    "Nicaragua": {"police": "118", "ambulance": "128", "pompiers": "115"},
    "Niger": {"police": "17", "ambulance": "15", "pompiers": "18"},
    "Nigéria": {"police": "112", "ambulance": "112", "pompiers": "112"},
    "Niue": {"police": "999", "ambulance": "999", "pompiers": "999"},
    "Norvège": {"police": "112", "ambulance": "113", "pompiers": "110"},
    "Nouvelle-Calédonie": {"police": "17", "ambulance": "15", "pompiers": "18"},
    "Nouvelle-Zélande": {"police": "111", "ambulance": "111", "pompiers": "111"},
    "Oman": {"police": "9999", "ambulance": "9999", "pompiers": "9999"},
    "Ouganda": {"police": "999", "ambulance": "911", "pompiers": "999"},
    "Ouzbékistan": {"police": "102", "ambulance": "103", "pompiers": "101"},
    "Pakistan": {"police": "15", "ambulance": "1122", "pompiers": "16"},
    "Palaos": {"police": "911", "ambulance": "911", "pompiers": "911"},
    "Palestine": {"police": "100", "ambulance": "101", "pompiers": "102"},
    "Panama": {"police": "104", "ambulance": "911", "pompiers": "103"},
    "Papouasie-Nouvelle-Guinée": {"police": "112", "ambulance": "111", "pompiers": "110"},
    "Paraguay": {"police": "911", "ambulance": "141", "pompiers": "132"},
    "Pays-Bas": {"police": "112", "ambulance": "112", "pompiers": "112"},
    "Pérou": {"police": "105", "ambulance": "106", "pompiers": "116"},
    "Philippines": {"police": "911", "ambulance": "911", "pompiers": "911"},
    "Pologne": {"police": "112", "ambulance": "112", "pompiers": "112"},
    "Polynésie française": {"police": "17", "ambulance": "15", "pompiers": "18"},
    "Porto Rico": {"police": "911", "ambulance": "911", "pompiers": "911"},
    "Portugal": {"police": "112", "ambulance": "112", "pompiers": "112"},
    "Qatar": {"police": "999", "ambulance": "999", "pompiers": "999"},
    "République centrafricaine": {"police": "117", "ambulance": "1220", "pompiers": "118"},
    "République démocratique du Congo": {"police": "112", "ambulance": "112", "pompiers": "118"},
    "République dominicaine": {"police": "911", "ambulance": "911", "pompiers": "911"},
    "République du Congo": {"police": "117", "ambulance": "118", "pompiers": "118"},
    "République tchèque": {"police": "112", "ambulance": "112", "pompiers": "112"},
    "Réunion": {"police": "17", "ambulance": "15", "pompiers": "18"},
    "Roumanie": {"police": "112", "ambulance": "112", "pompiers": "112"},
    "Royaume-Uni": {"police": "999", "ambulance": "999", "pompiers": "999"},
    "Russie": {"police": "102", "ambulance": "103", "pompiers": "101"},
    "Rwanda": {"police": "112", "ambulance": "912", "pompiers": "111"},
    "Saint-Christophe-et-Niévès": {"police": "911", "ambulance": "911", "pompiers": "911"},
    "Saint-Marin": {"police": "112", "ambulance": "112", "pompiers": "112"},
    "Saint-Martin": {"police": "17", "ambulance": "15", "pompiers": "18"},
    "Saint-Pierre-et-Miquelon": {"police": "17", "ambulance": "15", "pompiers": "18"},
    "Saint-Vincent-et-les-Grenadines": {"police": "999", "ambulance": "999", "pompiers": "999"},
    "Sainte-Hélène": {"police": "999", "ambulance": "999", "pompiers": "999"},
    "Sainte-Lucie": {"police": "999", "ambulance": "911", "pompiers": "911"},
    "Samoa": {"police": "995", "ambulance": "996", "pompiers": "994"},
    "Samoa américaines": {"police": "911", "ambulance": "911", "pompiers": "911"},
    "Sao Tomé-et-Principe": {"police": "222222", "ambulance": "112", "pompiers": "112"},
    "Sénégal": {"police": "17", "ambulance": "15", "pompiers": "18"},
    "Serbie": {"police": "192", "ambulance": "194", "pompiers": "193"},
    "Seychelles": {"police": "999", "ambulance": "151", "pompiers": "999"},
    "Sierra Leone": {"police": "999", "ambulance": "999", "pompiers": "019"},
    "Singapour": {"police": "999", "ambulance": "995", "pompiers": "995"},
    "Slovaquie": {"police": "112", "ambulance": "112", "pompiers": "112"},
    "Slovénie": {"police": "113", "ambulance": "112", "pompiers": "112"},
    "Somalie": {"police": "888", "ambulance": "999", "pompiers": "555"},
    "Soudan": {"police": "999", "ambulance": "999", "pompiers": "999"},
    "Soudan du Sud": {"police": "777", "ambulance": "999", "pompiers": "999"},
    "Sri Lanka": {"police": "119", "ambulance": "110", "pompiers": "110"},
    "Suède": {"police": "112", "ambulance": "112", "pompiers": "112"},
    "Suisse": {"police": "117", "ambulance": "144", "pompiers": "118"},
    "Suriname": {"police": "115", "ambulance": "113", "pompiers": "110"},
    "Syrie": {"police": "112", "ambulance": "110", "pompiers": "113"},
    "Tadjikistan": {"police": "102", "ambulance": "103", "pompiers": "101"},
    "Taïwan": {"police": "110", "ambulance": "119", "pompiers": "119"},
    "Tanzanie": {"police": "112", "ambulance": "114", "pompiers": "115"},
    "Tchad": {"police": "17", "ambulance": "22514242", "pompiers": "18"},
    "Thaïlande": {"police": "191", "ambulance": "1669", "pompiers": "199"},
    "Timor oriental": {"police": "112", "ambulance": "110", "pompiers": "115"},
    "Togo": {"police": "117", "ambulance": "8209", "pompiers": "118",
            "CHU Campus" : "22 25 77 68",
            "CHU Sylvanus-Olympio":"22 21 25 01",
            "CMS Vidosa":"22 62 81 68",
            "CMS Gratia":"22 25 37 60",
            "CMS Shalom":"22 46 07 50",
            "CMS Sacré-Cœur Junior":"23 21 55 25", 
            "CMS Sœur Pura Pagani":"23 35 97 94",
            "CMS Sainte-Marie-Madeleine": "22 51 00 66",
            "CMS Jireh":"22 38 94 88",
            "USP Agome-Yoh":"24 41 00 81"},
    "Tonga": {"police": "922", "ambulance": "933", "pompiers": "999"},
    "Trinité-et-Tobago": {"police": "999", "ambulance": "811", "pompiers": "990"},
    "Tunisie": {"police": "197", "ambulance": "190", "pompiers": "198"},
    "Turkménistan": {"police": "102", "ambulance": "103", "pompiers": "101"},
    "Turquie": {"police": "112", "ambulance": "112", "pompiers": "112"},
    "Tuvalu": {"police": "911", "ambulance": "911", "pompiers": "911"},
    "Ukraine": {"police": "112", "ambulance": "112", "pompiers": "112"},
    "Uruguay": {"police": "911", "ambulance": "105", "pompiers": "104"},
    "Vanuatu": {"police": "111", "ambulance": "112", "pompiers": "113"},
    "Vatican": {"police": "112", "ambulance": "112", "pompiers": "112"},
    "Venezuela": {"police": "911", "ambulance": "911", "pompiers": "911"},
    "Viêt Nam": {"police": "113", "ambulance": "115", "pompiers": "114"},
    "Yémen": {"police": "194", "ambulance": "191", "pompiers": "191"},
    "Zambie": {"police": "999", "ambulance": "992", "pompiers": "993"},
    "Zimbabwe": {"police": "995", "ambulance": "994", "pompiers": "993"}}

#page
def main(page: ft.Page):
    # caracteristique de l'application
    page.title = "Important numbers"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.theme_mode = ft.ThemeMode.DARK
    page.bgcolor = "#000000"

    # liste (scrollable) qui affichera les résultats de la recherche
    liste_resultats = ft.ListView(expand=True, spacing=10, padding=20)

    def filter(e):
        texte_recherche = enlever_accents(e.control.value.lower().strip())
        liste_resultats.controls.clear()

        if not texte_recherche:
            page.update()
            return

        for pays, numeros in base_de_donner_pays.items():
            if texte_recherche in enlever_accents (pays.lower()):
                liste_resultats.controls.append(creer_carte_pays(pays, numeros))
        page.update()

    # champ de recherche, relié à filter() via on_change
    champ_recherche = ft.TextField(
        label="chercher le numeros d'urgence",
        autofocus=True,
        on_change=filter,
    )

    page.add(
        champ_recherche,
        liste_resultats,
    )

#fonction d'extras cacher
def creer_carte_pays(pays,numeros):
    #numeros toujours visibles
    contenu_principal=ft.Column(
        [
            ft.Text(pays, weight=ft.FontWeight.W_500),
            ft.Container(height=6),
            ft.Text(f"Police:{numeros['police']}",size=13,color=ft.Colors.GREY_400),
            ft.Text(f"Ambulance:{numeros['ambulance']}",size=13,color=ft.Colors.GREY_400),
            ft.Text(f"Pompier:{numeros['pompiers']}",size=13,color=ft.Colors.GREY_400),
        ],
        spacing=4
)
#on recupere uniquement les cles supplement
    extras = {
        cle: valeur
        for cle, valeur in numeros.items()   
        if cle not in ("police", "ambulance", "pompiers")
    }
#si aucun extra, on renvoie directement a la carte simple sans fleche

    if not extras:
        return ft.Card(
        content=ft.Container(content=contenu_principal, padding=16)
    )
#
    icone_fleche = ft.Icon(ft.Icons.KEYBOARD_ARROW_DOWN, size=16, color=ft.Colors.GREY_500, animate_rotation=200)
    details_supplementaires = ft.Column(
        [ft.Text(f"{cle}:{valeur}", size=13, color=ft.Colors.GREY_400) for cle, valeur in extras.items()],
        visible=False,
        spacing=4
    )

    def toggle(e):
        details_supplementaires.visible = not details_supplementaires.visible
        icone_fleche.rotate = 3.1416 if details_supplementaires.visible else 0
        icone_fleche.update()
        details_supplementaires.update()

    bouton_plus = ft.Container(
        content=ft.Row(
            [ft.Text("plus de numeros", size=13, color=ft.Colors.GREY_500), icone_fleche],
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=6
        ),
        on_click=toggle,
        padding=ft.Padding.only(top=10, bottom=10),
        border=ft.Border.only(top=ft.BorderSide(0.5, ft.Colors.GREY_800)),
    )

    return ft.Card(
        content=ft.Container(
            content=ft.Column([
                ft.Container(content=contenu_principal, padding=16),
                bouton_plus,
                ft.Container(content=details_supplementaires, padding=ft.Padding.only(left=16, right=16, bottom=12))
            ], spacing=0)
        )
    )  

ft.app(target=main)