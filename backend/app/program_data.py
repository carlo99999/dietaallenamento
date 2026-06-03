"""Dati strutturati del programma di allenamento e nutrizione.

Sola lettura: rispecchia `scheda-bjj-ipertrofia-t1d.md`.
Profilo: atleta BJJ agonista, diabetico tipo 1, natural, 85->90 kg, 180 cm.
Vincoli: pesi SEMPRE dopo il BJJ -> sessioni brevi (~35-40') con alzata
prioritaria + superserie antagoniste. Back squat (no front squat). Garage gym.
"""

ATHLETE = {
    "sport": "Brazilian Jiu-Jitsu (agonista)",
    "sex": "M",
    "height_cm": 180,
    "weight_current_kg": 85,
    "weight_target_kg": 90,
    "level": "intermedio-avanzato",
    "natural": True,
    "diabetes": "Tipo 1 (insulino-dipendente, gestione con CGM)",
    "primary_goal": "Ipertrofia (focus upper body)",
    "secondary_goal": "Mantenere performance, mobilita e resistenza BJJ",
    "rate_of_gain_kg_week": "0.2 - 0.35",
    "timeline": "~5-7 mesi per arrivare a 90 kg in lean bulk",
}

# --- Sessioni di allenamento ---------------------------------------------
# Ogni esercizio: name, sets, reps, rir, rest, note, priority, superset (gruppo)

SPLIT_4DAY = [
    {
        "id": "G1",
        "name": "Upper Push-focus",
        "duration": "~40'",
        "focus": "Petto alto + spalle",
        "exercises": [
            {"name": "Panca inclinata bilanciere (30°)", "sets": 4, "reps": "6-8", "rir": "2", "rest": "2.5'", "note": "Per primo, fresco. Petto alto.", "priority": True, "superset": None},
            {"name": "Military press in piedi", "sets": 3, "reps": "6-8", "rir": "2", "rest": "90\" a fine coppia", "note": "Antagonista del pull.", "priority": False, "superset": "B"},
            {"name": "Trazioni zavorrate", "sets": 3, "reps": "6-8", "rir": "2", "rest": "90\" a fine coppia", "note": "Volume pull extra (utile grappling).", "priority": False, "superset": "B"},
            {"name": "Dip zavorrati", "sets": 3, "reps": "8-10", "rir": "1-2", "rest": "75\" a fine coppia", "note": "Tricipiti/petto basso.", "priority": False, "superset": "C"},
            {"name": "Alzate laterali KB", "sets": 3, "reps": "15", "rir": "1", "rest": "75\" a fine coppia", "note": "Deltoide laterale.", "priority": False, "superset": "C"},
            {"name": "Ab-wheel (anti-estensione)", "sets": 2, "reps": "8-10", "rir": "-", "rest": "45\"", "note": "Core grappling.", "priority": False, "superset": None},
        ],
    },
    {
        "id": "G2",
        "name": "Lower",
        "duration": "~30'",
        "focus": "Mantenimento, basso DOMS",
        "exercises": [
            {"name": "Back squat", "sets": 4, "reps": "4-6", "rir": "2-3", "rest": "3'", "note": "Profondita controllata, volume contenuto.", "priority": True, "superset": None},
            {"name": "Romanian Deadlift (RDL)", "sets": 3, "reps": "6-8", "rir": "2", "rest": "90\" a fine coppia", "note": "Catena posteriore.", "priority": False, "superset": "B"},
            {"name": "KB swing", "sets": 3, "reps": "15", "rir": "esplosivo", "rest": "90\" a fine coppia", "note": "Potenza anca, basso DOMS.", "priority": False, "superset": "B"},
            {"name": "Pallof press (anti-rotazione)", "sets": 2, "reps": "10/lato", "rir": "-", "rest": "45\"", "note": "Core grappling.", "priority": False, "superset": None},
        ],
    },
    {
        "id": "G3",
        "name": "Upper Pull-focus",
        "duration": "~40'",
        "focus": "Dorso largo/spesso + braccia + trap/collo",
        "exercises": [
            {"name": "Trazioni zavorrate (pronazione)", "sets": 4, "reps": "5-8", "rir": "2", "rest": "2.5'", "note": "Per prime, fresco. Dorso largo.", "priority": True, "superset": None},
            {"name": "Rematore bilanciere", "sets": 3, "reps": "6-8", "rir": "2", "rest": "90\" a fine coppia", "note": "Spessore dorso.", "priority": False, "superset": "B"},
            {"name": "Panca piana bilanciere", "sets": 3, "reps": "6-8", "rir": "2", "rest": "90\" a fine coppia", "note": "Spinta orizzontale (antagonista).", "priority": False, "superset": "B"},
            {"name": "Shrug pesanti", "sets": 4, "reps": "10-12", "rir": "1", "rest": "75\" a fine coppia", "note": "Trapezi.", "priority": False, "superset": "C"},
            {"name": "Curl bilanciere", "sets": 3, "reps": "8-10", "rir": "1", "rest": "75\" a fine coppia", "note": "Bicipiti/grip.", "priority": False, "superset": "C"},
            {"name": "Collo (neck harness/manuale 4 direzioni)", "sets": 3, "reps": "12-15", "rir": "controllato", "rest": "45\"", "note": "Critico grappling, non saltarlo.", "priority": False, "superset": None},
        ],
    },
    {
        "id": "G4",
        "name": "Braccia/Spalle/Collo + Carry",
        "duration": "~35'",
        "focus": "Richiamo upper, basso impatto gambe",
        "exercises": [
            {"name": "KB clean & press", "sets": 4, "reps": "6/lato", "rir": "2", "rest": "2'", "note": "Per primo. Spalla + potenza + grip.", "priority": True, "superset": None},
            {"name": "Trazioni presa neutra", "sets": 3, "reps": "8-10", "rir": "1", "rest": "90\" a fine coppia", "note": "Dorso/bicipiti.", "priority": False, "superset": "B"},
            {"name": "Push-up su anelli", "sets": 3, "reps": "12-15", "rir": "1", "rest": "90\" a fine coppia", "note": "Petto/stabilita.", "priority": False, "superset": "B"},
            {"name": "Farmer carry KB", "sets": 3, "reps": "40 m", "rir": "pesante", "rest": "75\" a fine coppia", "note": "Trapezi/grip/core.", "priority": False, "superset": "C"},
            {"name": "Alzate laterali/posteriori", "sets": 3, "reps": "15", "rir": "1", "rest": "75\" a fine coppia", "note": "Deltoidi 3D.", "priority": False, "superset": "C"},
            {"name": "Turkish get-up (opzionale)", "sets": 2, "reps": "3/lato", "rir": "tecnico", "rest": "-", "note": "Se hai tempo/energia.", "priority": False, "superset": None},
        ],
    },
]

SPLIT_3DAY = [
    {
        "id": "A",
        "name": "Upper Push + Squat",
        "duration": "~40'",
        "focus": "Push + gambe",
        "exercises": [
            {"name": "Panca inclinata bilanciere", "sets": 4, "reps": "6-8", "rir": "2", "rest": "2.5'", "note": "Prioritario.", "priority": True, "superset": None},
            {"name": "Military press in piedi", "sets": 3, "reps": "6-8", "rir": "2", "rest": "90\" a fine coppia", "note": "", "priority": False, "superset": "B"},
            {"name": "Trazioni zavorrate", "sets": 3, "reps": "6-8", "rir": "2", "rest": "90\" a fine coppia", "note": "", "priority": False, "superset": "B"},
            {"name": "Back squat", "sets": 3, "reps": "5", "rir": "2-3", "rest": "3'", "note": "Basso volume.", "priority": False, "superset": None},
            {"name": "Ab-wheel (anti-estensione)", "sets": 2, "reps": "8-10", "rir": "-", "rest": "45\"", "note": "", "priority": False, "superset": None},
        ],
    },
    {
        "id": "B",
        "name": "Upper Pull + Hinge",
        "duration": "~40'",
        "focus": "Pull + catena posteriore",
        "exercises": [
            {"name": "Trazioni zavorrate", "sets": 4, "reps": "5-8", "rir": "2", "rest": "2.5'", "note": "Prioritario.", "priority": True, "superset": None},
            {"name": "Rematore bilanciere", "sets": 4, "reps": "6-8", "rir": "2", "rest": "90\" a fine coppia", "note": "", "priority": False, "superset": "B"},
            {"name": "Dip zavorrati", "sets": 3, "reps": "8-10", "rir": "2", "rest": "90\" a fine coppia", "note": "", "priority": False, "superset": "B"},
            {"name": "Romanian Deadlift (RDL)", "sets": 3, "reps": "6-8", "rir": "2", "rest": "2.5'", "note": "", "priority": False, "superset": None},
            {"name": "Shrug pesanti", "sets": 3, "reps": "12", "rir": "1", "rest": "60\" a fine coppia", "note": "", "priority": False, "superset": "D"},
            {"name": "Collo (4 direzioni)", "sets": 3, "reps": "15", "rir": "controllato", "rest": "60\" a fine coppia", "note": "", "priority": False, "superset": "D"},
        ],
    },
    {
        "id": "C",
        "name": "Full body / richiamo",
        "duration": "~35'",
        "focus": "Total body",
        "exercises": [
            {"name": "KB clean & press", "sets": 4, "reps": "6/lato", "rir": "2", "rest": "2'", "note": "Prioritario.", "priority": True, "superset": None},
            {"name": "Panca piana bilanciere", "sets": 3, "reps": "6-8", "rir": "2", "rest": "90\" a fine coppia", "note": "", "priority": False, "superset": "B"},
            {"name": "Trazioni presa neutra", "sets": 3, "reps": "8-10", "rir": "1", "rest": "90\" a fine coppia", "note": "", "priority": False, "superset": "B"},
            {"name": "KB swing", "sets": 4, "reps": "15", "rir": "esplosivo", "rest": "75\" a fine coppia", "note": "", "priority": False, "superset": "C"},
            {"name": "Farmer carry", "sets": 3, "reps": "40 m", "rir": "pesante", "rest": "75\" a fine coppia", "note": "", "priority": False, "superset": "C"},
            {"name": "Pallof press (anti-rotazione)", "sets": 2, "reps": "10/lato", "rir": "-", "rest": "45\"", "note": "", "priority": False, "superset": None},
        ],
    },
]

# --- Periodizzazione 12 settimane ----------------------------------------
PERIODIZATION = [
    {"week": 1, "focus": "Accumulo", "intensity": "Moderata", "volume": "Medio", "rir": "3", "bjj": "Tecnica"},
    {"week": 2, "focus": "Accumulo", "intensity": "Moderata", "volume": "Medio-alto", "rir": "2-3", "bjj": "Sparring moderato"},
    {"week": 3, "focus": "Accumulo", "intensity": "Moderata-alta", "volume": "Alto", "rir": "2", "bjj": "Sparring moderato"},
    {"week": 4, "focus": "DELOAD", "intensity": "Bassa (-40% vol)", "volume": "Basso", "rir": "4", "bjj": "Gara/test o sparring alto"},
    {"week": 5, "focus": "Intensificazione", "intensity": "Alta", "volume": "Medio", "rir": "2", "bjj": "Tecnica"},
    {"week": 6, "focus": "Intensificazione", "intensity": "Alta", "volume": "Medio-alto", "rir": "2", "bjj": "Sparring moderato"},
    {"week": 7, "focus": "Intensificazione", "intensity": "Alta", "volume": "Alto", "rir": "1-2", "bjj": "Sparring moderato"},
    {"week": 8, "focus": "DELOAD", "intensity": "Bassa", "volume": "Basso", "rir": "4", "bjj": "Sparring alto"},
    {"week": 9, "focus": "Peak ipertrofia", "intensity": "Alta", "volume": "Alto", "rir": "1-2", "bjj": "Tecnica"},
    {"week": 10, "focus": "Peak ipertrofia", "intensity": "Alta", "volume": "Molto alto", "rir": "1", "bjj": "Sparring moderato"},
    {"week": 11, "focus": "Peak ipertrofia", "intensity": "Alta", "volume": "Alto", "rir": "1", "bjj": "Sparring moderato"},
    {"week": 12, "focus": "DELOAD/Test", "intensity": "Bassa", "volume": "Basso", "rir": "4-5", "bjj": "Test forza/peso/comp"},
]

# --- Nutrizione -----------------------------------------------------------
NUTRITION = {
    "calories_target": 3300,
    "calories_range": "3200 - 3400 kcal (surplus ~ +250/300)",
    "macros": [
        {"macro": "Proteine", "g_per_kg": "2.0-2.2", "grams": "180-190 g", "kcal": 740, "pct": 22},
        {"macro": "Carboidrati", "g_per_kg": "4.5-5.5", "grams": "400-450 g", "kcal": 1700, "pct": 50},
        {"macro": "Grassi", "g_per_kg": "0.9-1.1", "grams": "~85 g", "kcal": 765, "pct": 23},
    ],
    "meal_example": [
        {"meal": "Colazione (pre-pesi)", "food": "80 g avena, 30 g whey, 1 banana, 15 g burro mandorle", "note": "Bolo ridotto pre-workout"},
        {"meal": "Intra-pesi", "food": "Acqua + elettroliti (+ destrosio se CGM in calo)", "note": "Glucosio rapido a portata"},
        {"meal": "Post-pesi", "food": "200 g riso, 180 g pollo, verdure, EVO", "note": "Carbo + proteine, glicogeno"},
        {"meal": "Spuntino", "food": "Yogurt greco 200 g, 40 g frutta secca, miele", "note": "Pre-BJJ a IG misto"},
        {"meal": "Pre-BJJ leggero", "food": "1 frutto + riso/gallette se glicemia bassa", "note": "Parti a 120-160 mg/dl"},
        {"meal": "Intra-BJJ", "food": "Gel/frutta secondo CGM", "note": "Anti-ipo"},
        {"meal": "Cena (post-BJJ)", "food": "250 g patate, 200 g manzo magro, verdure, EVO", "note": "Reintegro"},
        {"meal": "Pre-nanna", "food": "Yogurt greco/caseine + 15 g burro arachidi", "note": "Anti-ipo notturna (rilascio lento)"},
    ],
    "glycemic_strategy": {
        "pre": "Glicemia target 120-160 mg/dl. Riduci bolo pasto pre-workout (-25/-50%). Se <120: 15-20 g carbo rapidi.",
        "intra": "BJJ/sedute >60': 15-30 g carbo rapidi se glicemia scende verso 100 o trend in calo. Pesi puri <60': rischio ipo minore, possibile iper da adrenalina (non correggere durante).",
        "post": "Carbo + proteine entro 1-2h. Attenzione ipo tardiva: riduci basale serale (col medico) + spuntino notturno rilascio lento.",
        "double_session": "Carbo +50/80 g, spuntino tra le sessioni, massima allerta ipo notturna, allarme CGM piu alto.",
    },
    "recommended": ["Uova, pollo, tacchino, manzo magro, pesce azzurro", "Yogurt greco, whey/caseine", "Avena, riso, patate/patate dolci, legumi, frutta intera", "EVO, frutta secca, avocado, pesce grasso", "Verdura abbondante (fibra)"],
    "limit": ["Zuccheri rapidi liberi fuori dal peri-workout", "Alcol (rischio ipo ritardata)", "Pasti altissimo grasso+carbo (pizza/fritti)", "Ultra-processati"],
}

SUPPLEMENTS = [
    {"name": "Creatina monoidrato", "use": "Forza, massa, recupero", "dose": "5 g/die sempre", "note": "Sicura nel T1D. Alta priorita."},
    {"name": "Whey/Caseine", "use": "Quota proteica, MPS, spuntino notturno", "dose": "25-40 g/dose", "note": "Caseine pre-nanna anche anti-ipo lenta."},
    {"name": "Elettroliti (Na/K/Mg)", "use": "Idratazione, crampi, sudorazione", "dose": "Sodio peri-workout, Mg sera", "note": "Importanti col sudore del BJJ."},
    {"name": "Omega-3 (EPA/DHA)", "use": "Anti-infiammatorio, recupero, sensibilita insulinica", "dose": "2-3 g EPA+DHA/die", "note": "Beneficio extra T1D. Alta priorita."},
    {"name": "Citrullina malato", "use": "Pump, riduzione fatica", "dose": "6-8 g pre-workout", "note": "Effetto modesto ma utile."},
    {"name": "Caffeina", "use": "Performance, focus, forza", "dose": "3-5 mg/kg pre-workout", "note": "Puo mascherare l'ipo e alzare glicemia. Usa con CGM, evita la sera."},
    {"name": "Vitamina D", "use": "Ormonale, ossea, immunitaria", "dose": "Secondo esami", "note": "Comune carenza."},
    {"name": "Magnesio", "use": "Sonno, recupero, sensibilita insulinica", "dose": "200-400 mg sera", "note": "Utile per sonno e crampi."},
]

RECOVERY = {
    "sleep": "7.5-9h/notte, orari regolari. Driver #1 di ipertrofia e controllo glicemico.",
    "hrv": "Misura al mattino come trend. Calo persistente (>3gg) + sonno scarso = sovraccarico -> autoregola. L'iperglicemia notturna deprime l'HRV.",
    "stress": "Cortisolo alza glicemia e rallenta recupero. Box breathing post-sparring, luce mattutina.",
    "mobility": "Anche (90/90, frog), spalle (anelli, dislocazioni bastone), colonna toracica, polsi/caviglie. 10'/die > sessioni lunghe sporadiche.",
    "grappler": "Cura collo/cervicale, dita/polsi/gomiti (grip). Evita ghiaccio sistematico post-allenamento se l'obiettivo e ipertrofia.",
}

WEEKLY_SCHEDULE_4DAY = [
    {"day": "Lun", "bjj": "BJJ tecnico/drilling", "weights": "UPPER Push (G1)", "note": "Seduta piena; glicemia pre-pesi"},
    {"day": "Mar", "bjj": "BJJ sparring", "weights": "-", "note": "Solo tatami; glucosio a portata"},
    {"day": "Mer", "bjj": "BJJ tecnico/drilling", "weights": "UPPER Pull (G3)", "note": "Focus dorso/trap/collo"},
    {"day": "Gio", "bjj": "BJJ sparring", "weights": "-", "note": "Carbo extra, allerta ipo notturna"},
    {"day": "Ven", "bjj": "BJJ tecnico/leggero", "weights": "LOWER (G2)", "note": "Lontano da sparring"},
    {"day": "Sab", "bjj": "BJJ open mat", "weights": "Braccia/collo/carry (G4)", "note": "Se sparring duro: solo A + 1 superserie"},
    {"day": "Dom", "bjj": "OFF", "weights": "mobility 15'", "note": "Recupero pieno, monitora glicemia"},
]

TIPS = [
    "Il CGM guida tutto: pre, intra, post e notte. Tieni un log glicemia<->allenamento.",
    "Aspettati di ridurre l'insulina man mano che cresce la massa magra (gestiscilo col team medico).",
    "Sii ossessivo su collo, grip e trapezi: poco costo, grande valore protettivo.",
    "Lascia RIR in tasca: la fatica risparmiata va sul tatami.",
    "Mangia la quota maggiore di carbo intorno agli allenamenti.",
    "Pesati ogni mattina, ragiona sulla media settimanale.",
    "Pesi sempre dopo il BJJ: alzata prioritaria per prima, resto in superserie. Dopo sparring duro -> dose minima.",
]

SPLIT_TYPES = ["4day", "3day"]


def get_full_program() -> dict:
    return {
        "athlete": ATHLETE,
        "splits": {"4day": SPLIT_4DAY, "3day": SPLIT_3DAY},
        "periodization": PERIODIZATION,
        "nutrition": NUTRITION,
        "supplements": SUPPLEMENTS,
        "recovery": RECOVERY,
        "weekly_schedule_4day": WEEKLY_SCHEDULE_4DAY,
        "tips": TIPS,
        "split_types": SPLIT_TYPES,
    }
