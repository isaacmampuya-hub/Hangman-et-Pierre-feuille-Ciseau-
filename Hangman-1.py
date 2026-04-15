import flet as ft
import random
import unicodedata

def main(page: ft.Page):
    # --- CONFIGURATION DE LA PAGE ---
    page.title = "Le jeu du pendu 🪢🪢 "
    page.window_width = 600
    page.window_height = 900 
    page.theme_mode = ft.ThemeMode.LIGHT
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.scroll = "auto"

    state = {
        "mot_cible": "",
        "question": "",
        "indice": "",
        "categorie": "",
        "lettres_trouvees": [],
        "erreurs": 0,
        "pieces": 0,
        "record_lettres": 0,
        "pseudo": "",
        "indice_debloque": False
    }

    # --- BANQUE DE DONNÉES (10 CATÉGORIES x 10 QUESTIONS = 100) ---
    questions_pendu = [
        # --- 1. RDC (10) ---
        {"cat": "RDC", "question": "Quel grand royaume occupait l'embouchure du fleuve Congo ?", "answer": "ROYAUME KONGO", "hint": "Souverain : Mani Kongo."},
        {"cat": "RDC", "question": "Qui est le fondateur de l'Empire Luba ?", "answer": "KALALA ILUNGA", "hint": "Successeur de Kongolo Maniema."},
        {"cat": "RDC", "question": "En quelle année la RDC a-t-elle eu son indépendance ?", "answer": "1960", "hint": "Le 30 juin."},
        {"cat": "RDC", "question": "Qui fut le premier Premier ministre de la RDC ?", "answer": "PATRICE LUMUMBA", "hint": "Héros national."},
        {"cat": "RDC", "question": "Quel prophète a fondé un mouvement en 1921 ?", "answer": "SIMON KIMBANGU", "hint": "Il prêchait à Nkamba."},
        {"cat": "RDC", "question": "Quel était le nom de Kinshasa avant 1966 ?", "answer": "LEOPOLDVILLE", "hint": "Nom d'un roi belge."},
        {"cat": "RDC", "question": "Quel volcan a menacé Goma en 2021 ?", "answer": "NYIRAGONGO", "hint": "Lac de lave célèbre."},
        {"cat": "RDC", "question": "Quel animal endémique ressemble à une girafe et un zèbre ?", "answer": "OKAPI", "hint": "Forêt d'Ituri."},
        {"cat": "RDC", "question": "Qui a dirigé le pays de 1965 à 1997 ?", "answer": "MOBUTU SESE SEKO", "hint": "L'homme au bonnet de léopard."},
        {"cat": "RDC", "question": "Quelle est la monnaie officielle de la RDC ?", "answer": "FRANC CONGOLAIS", "hint": "Code : CDF."},

        # --- 2. CULTURE MONDIALE (10) ---
        {"cat": "Culture Mondiale", "question": "Quel est le plus grand pays du monde ?", "answer": "RUSSIE", "hint": "Sur deux continents."},
        {"cat": "Culture Mondiale", "question": "Où se trouve le musée du Louvre ?", "answer": "PARIS", "hint": "Capitale française."},
        {"cat": "Culture Mondiale", "question": "Quel fleuve traverse l'Égypte ?", "answer": "NIL", "hint": "Source des Pharaons."},
        {"cat": "Culture Mondiale", "question": "Quelle est la capitale du Japon ?", "answer": "TOKYO", "hint": "Anciennement Edo."},
        {"cat": "Culture Mondiale", "question": "Dans quel océan est Madagascar ?", "answer": "OCEAN INDIEN", "hint": "Est de l'Afrique."},
        {"cat": "Culture Mondiale", "question": "Quelle est la plus haute montagne ?", "answer": "EVEREST", "hint": "Himalaya."},
        {"cat": "Culture Mondiale", "question": "La langue la plus parlée par les natifs ?", "answer": "MANDARIN", "hint": "En Chine."},
        {"cat": "Culture Mondiale", "question": "Surnom de New York ?", "answer": "GROSSE POMME", "hint": "Big Apple."},
        {"cat": "Culture Mondiale", "question": "Le plus vaste désert chaud ?", "answer": "SAHARA", "hint": "Afrique du Nord."},
        {"cat": "Culture Mondiale", "question": "Qui a découvert l'Amérique en 1492 ?", "answer": "CHRISTOPHE COLOMB", "hint": "Navigateur génois."},

        # --- 3. LOGIQUE (10) ---
        {"cat": "Logique", "question": "Où enterre-t-on les rescapés d'un crash ?", "answer": "NULLE PART", "hint": "On n'enterre pas les vivants."},
        {"cat": "Logique", "question": "Si tu me nommes, je disparais. Qui suis-je ?", "answer": "SILENCE", "hint": "Chut !"},
        {"cat": "Logique", "question": "Plus lourd : 1kg de plumes ou 1kg de fer ?", "answer": "EGALITE", "hint": "1kg = 1kg."},
        {"cat": "Logique", "question": "Combien de fois peut-on soustraire 5 de 25 ?", "answer": "UNE FOIS", "hint": "Après c'est 20."},
        {"cat": "Logique", "question": "Qu'est-ce qui monte mais ne descend jamais ?", "answer": "AGE", "hint": "Anniversaire."},
        {"cat": "Logique", "question": "Invention pour voir à travers les murs ?", "answer": "FENETRE", "hint": "Tout bête."},
        {"cat": "Logique", "question": "Qu'est-ce qui a un œil mais ne voit rien ?", "answer": "AIGUILLE", "hint": "Couture."},
        {"cat": "Logique", "question": "Le père de Jean a 3 fils : Pierre, Paul et ?", "answer": "JEAN", "hint": "Relis bien."},
        {"cat": "Logique", "question": "J'ai des clés mais pas de serrures ?", "answer": "PIANO", "hint": "Musique."},
        {"cat": "Logique", "question": "Si j'ai 3 pommes et t'en prends 2, combien en as-tu ?", "answer": "2", "hint": "Celles dans tes mains."},

        # --- 4. DEVINETTES (10) ---
        {"cat": "Devinette", "question": "Je tombe sans me blesser. Qui suis-je ?", "answer": "LA PLUIE", "hint": "Vient des nuages."},
        {"cat": "Devinette", "question": "Qu'est-ce qui court mais n'a pas de jambes ?", "answer": "L'EAU", "hint": "Dans la rivière."},
        {"cat": "Devinette", "question": "On m'achète pour manger, mais on ne me mange jamais ?", "answer": "ASSIETTE", "hint": "Vaisselle."},
        {"cat": "Devinette", "question": "Plus j'ai de gardiens, moins je suis gardé ?", "answer": "SECRET", "hint": "Chut !"},
        {"cat": "Devinette", "question": "Je commence la nuit et finit le matin ?", "answer": "N", "hint": "C'est une lettre."},
        {"cat": "Devinette", "question": "Qu'est-ce qui a des dents mais ne mord pas ?", "answer": "PEIGNE", "hint": "Pour les cheveux."},
        {"cat": "Devinette", "question": "Je suis noir quand je suis propre et blanc quand je suis sale ?", "answer": "TABLEAU", "hint": "En classe."},
        {"cat": "Devinette", "question": "Qu'est-ce qui appartient à toi mais les autres l'utilisent plus ?", "answer": "PRENOM", "hint": "Identité."},
        {"cat": "Devinette", "question": "Qu'est-ce qui devient de plus en plus mouillé au fur et à mesure qu'il sèche ?", "answer": "SERVIETTE", "hint": "Après la douche."},
        {"cat": "Devinette", "question": "Qu'est-ce qui a un cou mais pas de tête ?", "answer": "BOUTEILLE", "hint": "Contient du liquide."},

        # --- 5. MATHS (10) ---
        {"cat": "Maths", "question": "7 x 8 ?", "answer": "56", "hint": "Multiplication."},
        {"cat": "Maths", "question": "Carré de 12 ?", "answer": "144", "hint": "12 x 12."},
        {"cat": "Maths", "question": "Triangle avec un angle de 90° ?", "answer": "RECTANGLE", "hint": "Géométrie."},
        {"cat": "Maths", "question": "Secondes dans une heure ?", "answer": "3600", "hint": "60 x 60."},
        {"cat": "Maths", "question": "100 divisé par 0,5 ?", "answer": "200", "hint": "Double de 100."},
        {"cat": "Maths", "question": "Somme des angles d'un triangle ?", "answer": "180", "hint": "En degrés."},
        {"cat": "Maths", "question": "Racine carrée de 81 ?", "answer": "9", "hint": "9x9."},
        {"cat": "Maths", "question": "Nombre de côtés d'un hexagone ?", "answer": "6", "hint": "Comme un écrou."},
        {"cat": "Maths", "question": "Valeur approchée de Pi ?", "answer": "3,14", "hint": "Cercle."},
        {"cat": "Maths", "question": "Unité de mesure des angles ?", "answer": "DEGRE", "hint": "Petit cercle en haut."},

        # --- 6. HISTOIRE (10) ---
        {"cat": "Histoire", "question": "Qui était le chef des Français pendant la Révolution ?", "answer": "NAPOLEON", "hint": "Empereur plus tard."},
        {"cat": "Histoire", "question": "Guerre entre le Nord et le Sud aux USA ?", "answer": "SECESSION", "hint": "1861-1865."},
        {"cat": "Histoire", "question": "Civilisation des pyramides ?", "answer": "EGYPTIENNE", "hint": "Pharaons."},
        {"cat": "Histoire", "question": "Premier homme sur la lune ?", "answer": "NEIL ARMSTRONG", "hint": "1969."},
        {"cat": "Histoire", "question": "Qui a écrit la Déclaration d'Indépendance des USA ?", "answer": "THOMAS JEFFERSON", "hint": "3ème président."},
        {"cat": "Histoire", "question": "Naufrage célèbre en 1912 ?", "answer": "TITANIC", "hint": "Iceberg."},
        {"cat": "Histoire", "question": "Capitale de l'Empire Romain ?", "answer": "ROME", "hint": "Italie."},
        {"cat": "Histoire", "question": "Période après le Moyen-Âge ?", "answer": "RENAISSANCE", "hint": "Art et science."},
        {"cat": "Histoire", "question": "Dictateur allemand de la 2nde Guerre Mondiale ?", "answer": "ADOLF HITLER", "hint": "Triste célébrité."},
        {"cat": "Histoire", "question": "Révolution industrielle a commencé en ?", "answer": "ANGLETERRE", "hint": "Europe."},

        # --- 7. SPORTS (10) ---
        {"cat": "Sports", "question": "Combien de joueurs dans une équipe de foot ?", "answer": "11", "hint": "Sur le terrain."},
        {"cat": "Sports", "question": "Le plus grand basketteur (souvent cité) ?", "answer": "MICHAEL JORDAN", "hint": "Bulls de Chicago."},
        {"cat": "Sports", "question": "Sport de Rafael Nadal ?", "answer": "TENNIS", "hint": "Raquette."},
        {"cat": "Sports", "question": "Ville des JO 2024 ?", "answer": "PARIS", "hint": "France."},
        {"cat": "Sports", "question": "Le pays du Joga Bonito ?", "answer": "BRESIL", "hint": "5 étoiles au foot."},
        {"cat": "Sports", "question": "Course de 42,195 km ?", "answer": "MARATHON", "hint": "Endurance."},
        {"cat": "Sports", "question": "Couleur du maillot du leader du Tour de France ?", "answer": "JAUNE", "hint": "Cyclisme."},
        {"cat": "Sports", "question": "Qui est surnommé CR7 ?", "answer": "CRISTIANO RONALDO", "hint": "Portugais."},
        {"cat": "Sports", "question": "Art martial utilisant uniquement les pieds et mains ?", "answer": "KARATE", "hint": "Origine Japon."},
        {"cat": "Sports", "question": "Distance d'un penalty au foot (en mètres) ?", "answer": "11", "hint": "Point blanc."},

        # --- 8. CINEMA (10) ---
        {"cat": "Cinema", "question": "Réalisateur de Jurassic Park ?", "answer": "STEVEN SPIELBERG", "hint": "Dinosaures."},
        {"cat": "Cinema", "question": "Acteur de Iron Man ?", "answer": "ROBERT DOWNEY JR", "hint": "Marvel."},
        {"cat": "Cinema", "question": "Film avec des navis bleus ?", "answer": "AVATAR", "hint": "James Cameron."},
        {"cat": "Cinema", "question": "Le majordome de Batman ?", "answer": "ALFRED", "hint": "Fidèle allié."},
        {"cat": "Cinema", "question": "Saga avec des sabres laser ?", "answer": "STAR WARS", "hint": "La Force."},
        {"cat": "Cinema", "question": "Lion qui veut devenir roi ?", "answer": "SIMBA", "hint": "Disney."},
        {"cat": "Cinema", "question": "Agent secret 007 ?", "answer": "JAMES BOND", "hint": "Espion anglais."},
        {"cat": "Cinema", "question": "Ville du cinéma aux USA ?", "answer": "HOLLYWOOD", "hint": "Los Angeles."},
        {"cat": "Cinema", "question": "L'ogre vert de Dreamworks ?", "answer": "SHREK", "hint": "Mari de Fiona."},
        {"cat": "Cinema", "question": "Récompense suprême à Cannes ?", "answer": "PALME D'OR", "hint": "Festival."},

        # --- 9. ANIMES (10) ---
        {"cat": "Animes", "question": "Qui veut devenir le Roi des Pirates ?", "answer": "LUFFY", "hint": "One Piece."},
        {"cat": "Animes", "question": "Le ninja de Konoha ?", "answer": "NARUTO", "hint": "Uzumaki."},
        {"cat": "Animes", "question": "Protagoniste de Dragon Ball ?", "answer": "GOKU", "hint": "Saiyan."},
        {"cat": "Animes", "question": "Célèbre souris électrique ?", "answer": "PIKACHU", "hint": "Pokemon."},
        {"cat": "Animes", "question": "Anime avec un carnet de la mort ?", "answer": "DEATH NOTE", "hint": "Light Yagami."},
        {"cat": "Animes", "question": "Les géants mangent les humains dans ?", "answer": "ATTACK ON TITAN", "hint": "Eren Jager."},
        {"cat": "Animes", "question": "Alchimiste d'acier ?", "answer": "EDWARD ELRIC", "hint": "Fullmetal Alchemist."},
        {"cat": "Animes", "question": "Héros aux cheveux roses dans Fairy Tail ?", "answer": "NATSU", "hint": "Magie du feu."},
        {"cat": "Animes", "question": "Studio de Spirited Away ?", "answer": "GHIBLI", "hint": "Hayao Miyazaki."},
        {"cat": "Animes", "question": "Épéiste noir dans Sword Art Online ?", "answer": "KIRITO", "hint": "Jeu vidéo."},

        # --- 10. PHILOSOPHIE (10) ---
        {"cat": "Philosophie", "question": "Je pense, donc je suis ?", "answer": "DESCARTES", "hint": "René."},
        {"cat": "Philosophie", "question": "Maître de Platon ?", "answer": "SOCRATE", "hint": "A bu la ciguë."},
        {"cat": "Philosophie", "question": "Auteur de 'Ainsi parlait Zarathoustra' ?", "answer": "NIETZSCHE", "hint": "Le surhomme."},
        {"cat": "Philosophie", "question": "Philosophe de la caverne ?", "answer": "PLATON", "hint": "Élève de Socrate."},
        {"cat": "Philosophie", "question": "Penseur de l'existentialisme français ?", "answer": "JEAN PAUL SARTRE", "hint": "L'enfer, c'est les autres."},
        {"cat": "Philosophie", "question": "Discipline qui étudie la morale ?", "answer": "ETHIQUE", "hint": "Bien et Mal."},
        {"cat": "Philosophie", "question": "Philosophe stoïcien empereur ?", "answer": "MARC AURELE", "hint": "Rome."},
        {"cat": "Philosophie", "question": "Étude de la connaissance ?", "answer": "EPISTEMOLOGIE", "hint": "Science."},
        {"cat": "Philosophie", "question": "Le 'Prince' de la politique ?", "answer": "MACHIAVEL", "hint": "Nicolas."},
        {"cat": "Philosophie", "question": "Philosophe des Lumières (Candide) ?", "answer": "VOLTAIRE", "hint": "Français."},
    ]

    random.shuffle(questions_pendu)

    def normaliser(texte):
        return "".join(c for c in unicodedata.normalize('NFD', texte) if unicodedata.category(c) != 'Mn').upper()

    # --- COMPOSANTS VISUELS ---
    pseudo_display = ft.Text("", size=24, weight="bold", color="black")
    score_display = ft.Text("Pièces : 0 🪙", size=18, weight="w500", color="blue")
    record_display = ft.Text("Record (Lettres) : 0 ✍️", size=16, weight="bold", color="green")
    
    vies_text = ft.Text("x7", size=30, weight="bold")
    vies_display = ft.Row([ft.Text("❤️", size=30), vies_text], alignment="center")
    
    cat_display = ft.Text("", size=14, weight="bold", color="orange")
    question_area = ft.Text("", size=18, weight="bold", text_align="center", color="black")
    hint_area = ft.Text("Indice : Verrouillé 🔒", size=14, italic=True, color="grey")
    
    image_pendu_control = ft.Image(src="hang1.png", width=200, height=200)
    mot_display = ft.Text("", size=35, weight="bold") 
    message_final = ft.Text("", size=20, weight="bold")
    clavier = ft.Row(wrap=True, alignment="center")
    
    btn_suivant = ft.FilledButton(
        content=ft.Text("Question Suivante"), 
        on_click=lambda e: nouvelle_partie(),
        visible=False,
        bgcolor="green"
    )
    
    btn_rejouer = ft.FilledButton(
        content=ft.Text("Rejouer"), 
        on_click=lambda e: nouvelle_partie(),
        visible=False,
        bgcolor="red"
    )

    def actualiser_affichage():
        affichage = ""
        cible = normaliser(state["mot_cible"])
        for lettre in cible:
            if lettre == " ":
                affichage += "  "
            elif lettre in state["lettres_trouvees"]:
                affichage += lettre + " "
            else:
                affichage += "_ "
        
        mot_display.value = affichage
        vies_restantes = max(0, 7 - state["erreurs"])
        vies_text.value = f"x{vies_restantes}"
        
        pseudo_display.value = state["pseudo"]
        score_display.value = f"Pièces : {state['pieces']} 🪙"
        record_display.value = f"Record (Lettres) : {state['record_lettres']} ✍️"
        cat_display.value = f"CATÉGORIE : {state['categorie']}"
        
        if state["indice_debloque"]:
            hint_area.value = f"Indice : {state['indice']}"
            hint_area.color = "blue"
        else:
            hint_area.value = "Indice : Verrouillé 🔒"
            hint_area.color = "grey"

        index_img = min(state["erreurs"], 7)
        image_pendu_control.src = f"hang{index_img + 1}.png"
        page.update()

    def terminer_manche(victoire):
        clavier.disabled = True
        if victoire:
            longueur = len(state["mot_cible"].replace(" ", ""))
            gain = 10 if longueur >= 10 else longueur
            state["pieces"] += gain
            message_final.value = f"EXCELLENT ! +{gain} pièces 🪙"
            message_final.color = "green"
            btn_suivant.visible = True
        else:
            message_final.value = f"PERDU... C'était : {state['mot_cible']}"
            message_final.color = "red"
            btn_rejouer.visible = True
        page.update()

    def verifier_lettre(e):
        lettre = e.control.content.value
        e.control.disabled = True
        cible = normaliser(state["mot_cible"])
        
        if lettre in cible:
            state["lettres_trouvees"].append(lettre)
            state["record_lettres"] += 1 
            e.control.bgcolor = "green"
        else:
            state["erreurs"] += 1
            e.control.bgcolor = "red"
        
        e.control.color = "white"
        actualiser_affichage()

        if "_" not in mot_display.value.replace(" ", ""):
            terminer_manche(victoire=True)
        elif state["erreurs"] >= 7:
            terminer_manche(victoire=False)

    def nouvelle_partie(e=None):
        item = random.choice(questions_pendu)
        state["mot_cible"] = item["answer"]
        state["question"] = item["question"]
        state["indice"] = item["hint"]
        state["categorie"] = item["cat"]
        state["lettres_trouvees"] = []
        state["erreurs"] = 0
        state["indice_debloque"] = False
        message_final.value = ""
        question_area.value = state["question"]
        btn_suivant.visible = False
        btn_rejouer.visible = False
        actualiser_affichage()
        generer_clavier()
        page.update()

    def generer_clavier():
        clavier.controls.clear()
        clavier.disabled = False
        clavier_chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789,"
        for char in clavier_chars:
            clavier.controls.append(
                ft.FilledButton(content=ft.Text(char), on_click=verifier_lettre)
            )

    def demarrer_jeu(e):
        if not pseudo_input.value:
            pseudo_input.error_text = "Entre ton pseudo !"
            page.update()
            return
        state["pseudo"] = pseudo_input.value
        page.clean()
        page.add(
            ft.Column([
                ft.Column([
                    pseudo_display, score_display, record_display,
                ], horizontal_alignment="center", spacing=2),
                vies_display,
                ft.Container(
                    content=ft.Column([
                        cat_display, question_area, hint_area,
                        ft.Row([
                            ft.ElevatedButton("🔓 Phrase (15 🪙)", on_click=lambda _: acheter_aide("phrase"), icon="lightbulb_outline"),
                            ft.ElevatedButton("💡 Lettre (5 🪙)", on_click=lambda _: acheter_aide("lettre"), icon="help_outline"),
                        ], alignment="center")
                    ], horizontal_alignment="center"),
                    padding=15, bgcolor="#f5f5f5", border_radius=10
                ),
                image_pendu_control,
                mot_display,
                message_final,
                clavier,
                ft.Container(height=20),
                ft.Row([btn_suivant, btn_rejouer], alignment="center")
            ], horizontal_alignment="center")
        )
        nouvelle_partie()

    def acheter_aide(type_aide):
        prix = 5 if type_aide == "lettre" else 15
        if state["pieces"] >= prix:
            state["pieces"] -= prix
            if type_aide == "phrase":
                state["indice_debloque"] = True
            else:
                cible = normaliser(state["mot_cible"])
                lettres_manquantes = [l for l in cible if l not in [" ", ","] and l not in state["lettres_trouvees"]]
                if lettres_manquantes:
                    lettre_aide = random.choice(lettres_manquantes)
                    state["lettres_trouvees"].append(lettre_aide)
                    for btn in clavier.controls:
                        if btn.content.value == lettre_aide:
                            btn.disabled = True
            actualiser_affichage()
            if "_" not in mot_display.value.replace(" ", ""):
                terminer_manche(victoire=True)
        else:
            message_final.value = "Pas assez de pièces ! 🪙"
            message_final.color = "orange"
            page.update()

    pseudo_input = ft.TextField(label="Ton Pseudo", width=300, text_align="center")
    btn_start = ft.FilledButton(content=ft.Text("Lancer le Quiz"), on_click=demarrer_jeu)
    
    page.add(
        ft.Text("LE JEU DU PENDU 🪢🪢 ", size=40, weight="bold", color="blue"),
        pseudo_input,
        btn_start
    )

if __name__ == "__main__":
    ft.app(target=main, assets_dir=".")