import sqlite3, os

DB_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "database.db")
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()
cursor.execute("DELETE FROM projects")

projects = [
    # ── ALU ─────────────────────────────────────────────────
    ("Rénovation Devanture Commerce Aluminium",
     "Dépose complète des anciens châssis d'une devanture commerciale et pose de nouveaux châssis aluminium blanc grand format. Résultat moderne et lumineux.",
     "alu",
     "/static/images/alu/alu1_avant.jpeg", "/static/images/alu/alu1_apres.jpeg",
     "Belgique", 2024),

    ("Remplacement Châssis Commerce ALU",
     "Dépose totale des châssis existants d'un local commercial et installation de nouveaux profils aluminium blanc avec double vitrage. Transformation spectaculaire de la façade.",
     "alu",
     "/static/images/alu/alu2_avant.jpeg", "/static/images/alu/alu2_apres.jpeg",
     "Belgique", 2024),

    ("Verrière Aluminium Anthracite",
     "Création d'une grande verrière aluminium anthracite sur structure existante. Châssis sur mesure avec vitrage isolant, apport de lumière naturelle spectaculaire.",
     "alu",
     "/static/images/alu/alu3_avant.jpeg", "/static/images/alu/alu3_apres.jpeg",
     "Belgique", 2024),

    ("Rénovation Façade Commerce",
     "Transformation complète d'une façade dégradée en devanture commerciale moderne avec châssis aluminium anthracite grand format et bardage gris.",
     "alu",
     "/static/images/alu/alu4_avant.jpeg", "/static/images/alu/alu4_apres.jpeg",
     "Bruxelles", 2024),

    ("Rénovation Immeuble de Bureaux",
     "Remplacement des châssis vétustes d'un immeuble de bureaux par des profils aluminium anthracite avec bardage composite. Isolation thermique renforcée.",
     "alu",
     "/static/images/alu/alu5_avant.jpeg", "/static/images/alu/alu5_apres.jpeg",
     "Bruxelles", 2024),

    ("Rénovation Façade & Surélévation",
     "Rénovation complète d'une façade avec nouveaux châssis aluminium anthracite et surélévation contemporaine. Transformation radicale du bâtiment.",
     "alu",
     "/static/images/alu/alu6_avant.jpeg", "/static/images/alu/alu6_apres.jpeg",
     "Belgique", 2024),

    ("Remplacement Devanture Commerce",
     "Dépose d'une ancienne devanture noire et installation de nouveaux châssis aluminium anthracite avec vitrage grand format. Look épuré et contemporain.",
     "alu",
     "/static/images/alu/alu7_avant.jpeg", "/static/images/alu/alu7_apres.jpeg",
     "Belgique", 2024),

    # ── PVC ─────────────────────────────────────────────────
    ("Construction Neuve & Châssis PVC",
     "Pose de châssis PVC blanc sur construction neuve. Fenêtres et baie vitrée double vitrage haute isolation.",
     "pvc",
     "/static/images/pvc/pvc1_avant.jpeg", "/static/images/pvc/pvc1_apres.jpeg",
     "Belgique", 2023),

    ("Remplacement Châssis Appartement",
     "Dépose des anciens châssis vétustes avec balcon. Nouveaux châssis PVC blanc double vitrage, isolation thermique améliorée.",
     "pvc",
     "/static/images/pvc/pvc2_avant.jpeg", "/static/images/pvc/pvc2_apres.jpeg",
     "Belgique", 2023),

    ("Rénovation Suite Incendie",
     "Remplacement complet des châssis après sinistre incendie. Nouveaux châssis PVC anthracite sur l'ensemble de la façade.",
     "pvc",
     "/static/images/pvc/pvc4_avant.jpeg", "/static/images/pvc/pvc4_apres.jpeg",
     "Bruxelles", 2024),

    ("Rénovation Baie Vitrée Maison Brique",
     "Remplacement d'une ancienne fenêtre à petits carreaux bois par une grande baie vitrée avec double vitrage haute isolation. Ouverture sur jardin et apport de lumière exceptionnel.",
     "pvc",
     "/static/images/pvc/pvc5_avant.jpeg", "/static/images/pvc/pvc5_apres.jpeg",
     "Belgique", 2024),

    # ── PORTAIL ─────────────────────────────────────────────
    ("Portail Battant Fer Forgé",
     "Pose d'un portail battant en fer forgé noir avec clôture assortie. Style classique et élégant, motorisation incluse.",
     "portail",
     "/static/images/portail/portail1_avant.jpeg", "/static/images/portail/portail1_apres.jpeg",
     "Belgique", 2023),

    ("Portail & Clôture Aluminium",
     "Pose d'un portail battant aluminium avec panneau plein et clôture latérale. Intimité et sécurité garanties.",
     "portail",
     "/static/images/portail/portail3_avant.jpeg", "/static/images/portail/portail3_apres.jpeg",
     "Belgique", 2024),

    ("Portail Battant Classique",
     "Remplacement d'une entrée par un portail battant fer forgé noir motorisé avec boîte aux lettres intégrée.",
     "portail",
     "/static/images/portail/portail4_avant.jpeg", "/static/images/portail/portail4_apres.jpeg",
     "Belgique", 2024),

    # ── BOIS ────────────────────────────────────────────────
    ("Rénovation Façade Commerce Bois",
     "Transformation complète d'une ancienne façade commerciale avec pose de nouveaux châssis et portes en bois sur mesure. Finition chaleureuse et élégante.",
     "bois",
     "/static/images/bois/bois1_avant.jpeg", "/static/images/bois/bois1_apres.jpeg",
     "Belgique", 2024),

    ("Restaurant Façade Bois Naturel",
     "Création d'une nouvelle devanture en bois massif avec grandes surfaces vitrées pour restaurant. Cachet authentique et luminosité maximale.",
     "bois",
     "/static/images/bois/bois2_avant.JPG", "/static/images/bois/bois2_apres.JPG",
     "Belgique", 2024),

    ("Rénovation Châssis Immeuble Bois",
     "Remplacement des anciens châssis par de nouveaux profils bois anthracite avec conservation du style architectural d'origine.",
     "bois",
     "/static/images/bois/bois3_avant.JPG", "/static/images/bois/bois3_apres.JPG",
     "Belgique", 2024),

    ("Façade Classique Gris & Bois",
     "Rénovation complète d'une façade résidentielle avec nouveaux châssis bois foncé et finitions classiques haut de gamme.",
     "bois",
     "/static/images/bois/bois4_avant.JPG", "/static/images/bois/bois4_apres.JPG",
     "Belgique", 2024),

    ("Remplacement Devanture Commerce Bois",
     "Dépose complète d'une ancienne devanture commerciale et installation d'une nouvelle structure bois moderne avec vitrage sécurisé.",
     "bois",
     "/static/images/bois/bois5_avant.JPG", "/static/images/bois/bois5_apres.JPG",
     "Belgique", 2024),

    ("Châssis Bois Restaurant Contemporain",
     "Pose de nouveaux châssis bois sur restaurant avec design contemporain et vitrages grand format pour une visibilité maximale.",
     "bois",
     "/static/images/bois/bois6_avant.jpeg", "/static/images/bois/bois6_apres.jpeg",
     "Belgique", 2024),

    ("Rénovation Baie Vitrée Bois",
     "Transformation d'une ancienne ouverture en baie vitrée bois élégante avec conservation du cachet architectural existant.",
     "bois",
     "/static/images/bois/bois7_avant.JPG", "/static/images/bois/bois7_apres.JPG",
     "Belgique", 2024),

    ("Modernisation Façade Résidentielle",
     "Installation de nouveaux châssis bois sur façade résidentielle avec amélioration thermique et esthétique contemporaine.",
     "bois",
     "/static/images/bois/bois8_avant.jpg", "/static/images/bois/bois8_apres.JPG",
     "Belgique", 2024),

    ("Commerce Bois Haut de Gamme",
     "Création d'une façade commerciale premium en bois naturel avec vitrages sur mesure et finitions artisanales.",
     "bois",
     "/static/images/bois/bois9_avant.JPG", "/static/images/bois/bois9_apres.jpeg",
     "Belgique", 2024),

    ("Nouvelle Devanture Bois Sur Mesure",
     "Pose d'une nouvelle devanture commerciale en bois avec portes vitrées et châssis réalisés entièrement sur mesure.",
     "bois",
     "/static/images/bois/bois10_avant.jpeg", "/static/images/bois/bois10_apres.jpeg",
     "Belgique", 2024),

    # ── PORTE BOIS ──────────────────────────────────────────
    ("Rénovation Porte d'Entrée Bois",
     "Remplacement d'une vieille porte d'entrée en bois abîmée par une nouvelle porte bois sur mesure blanc cassé avec panneaux moulurés.",
     "porte_bois",
     "/static/images/porte_bois/porte_bois1_avant.jpg", "/static/images/porte_bois/porte_bois1_apres.jpg",
     "Belgique", 2023),

    ("Remplacement Porte Double Bois",
     "Dépose d'une ancienne porte double verte et pose d'une nouvelle porte double bois anthracite avec imposte vitrée.",
     "porte_bois",
     "/static/images/porte_bois/porte_bois2_avant.jpg", "/static/images/porte_bois/porte_bois2_apres.jpg",
     "Belgique", 2023),

    ("Rénovation Porte Bois Bleue",
     "Remplacement d'une porte bois bleue vieillissante par une nouvelle porte bois blanc avec panneaux classiques.",
     "porte_bois",
     "/static/images/porte_bois/porte_bois3_avant.jpg", "/static/images/porte_bois/porte_bois3_apres.jpg",
     "Belgique", 2024),

    # ── BOÎTE AUX LETTRES ───────────────────────────────────
    ("Boîtes aux Lettres Collectives",
     "Installation d'un système de boîtes aux lettres collectives anthracite encastrées dans la porte d'entrée. Design épuré et fonctionnel.",
     "boite",
     "/static/images/boite/boite1_avant.jpeg", "/static/images/boite/boite1_apres.jpeg",
     "Belgique", 2024),

    ("Boîtes aux Lettres Immeuble",
     "Pose d'un ensemble de boîtes aux lettres aluminium anthracite pour immeuble collectif. Normes postales belges respectées.",
     "boite",
     "/static/images/boite/boite2_avant.jpeg", "/static/images/boite/boite2_apres.jpeg",
     "Belgique", 2024),

    # ── BARDAGE ─────────────────────────────────────────────
    ("Bardage Aluminium Noir Lames Verticales",
     "Pose d'un bardage aluminium anthracite à lames verticales sur façade en construction. Isolation renforcée et esthétique moderne.",
     "bardage",
     "/static/images/bardage/bardage1_avant.jpeg", "/static/images/bardage/bardage1_apres.jpeg",
     "Belgique", 2024),

    ("Bardage Composite Façade Latérale",
     "Habillage d'une façade latérale avec bardage composite anthracite. Protection optimale contre les intempéries et finition contemporaine.",
     "bardage",
     "/static/images/bardage/bardage2_avant.jpeg", "/static/images/bardage/bardage2_apres.jpeg",
     "Belgique", 2024),
]

cursor.executemany("""
INSERT INTO projects (title, description, category, before_image, after_image, location, year)
VALUES (?, ?, ?, ?, ?, ?, ?)
""", projects)

conn.commit()
conn.close()

total = len(projects)
print(f"✅ {total} projets insérés !")
print("   - ALU       : 7 projets")
print("   - PVC       : 4 projets")
print("   - Portail   : 3 projets")
print("   - Bois      : 10 projets")
print("   - Porte bois: 3 projets")
print("   - Boîte     : 2 projets")
print("   - Bardage   : 2 projets")
