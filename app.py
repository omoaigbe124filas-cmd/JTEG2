# ============================================================
# ZAMARA V4 - FULL COMPLETE EDITION
# 60 Chapters + 18 Characters + Save System + Endless
# Built by Josiah | Birnin Kebbi
# ============================================================
import streamlit as st
import random
import json
import base64

st.set_page_config(page_title="ZAMARA V4 - Full Game", page_icon="🌍", layout="wide")

# ============================================================
# 1. CHARACTERS - ALL 18 WITH PICTURE + POWER
# ============================================================
CHARACTERS = {
    "Amara - You": {"emoji": "🦸", "power": "Brave Heart", "power_val": 90, "desc": "Guardian from Birnin Kebbi. Brave, fast, chosen by Queen Nia.", "skill": "Zamarite Blast"},
    "Queen Nia": {"emoji": "👑", "power": "Royal Wisdom", "power_val": 98, "desc": "Queen of Zamara, 45, mother of kingdom. Wise, calm.", "skill": "Valley Shield"},
    "Prince Zane": {"emoji": "⚔️", "power": "Warrior Rage", "power_val": 88, "desc": "Son of Queen Nia, 19, hot-headed warrior.", "skill": "Fire Sword"},
    "Princess Adaeze": {"emoji": "💻", "power": "Hacker Mind", "power_val": 92, "desc": "Daughter, 17, fit hack any code, any door.", "skill": "Code Break"},
    "Kofi Engineer": {"emoji": "🔧", "power": "Build Anything", "power_val": 85, "desc": "From Ghana. Builds Sky Falcon, weapons, bridges.", "skill": "Build Weapon"},
    "Amina Healer": {"emoji": "🌿", "power": "Heal 100", "power_val": 90, "desc": "From Sokoto. Herbs + AI medicine. Heal anybody.", "skill": "Full Heal"},
    "Captain Tunde": {"emoji": "✈️", "power": "Sky Pilot", "power_val": 84, "desc": "From Lagos. Pilot of Sky Falcon. Fly like eagle.", "skill": "Sky Dive"},
    "Mama Kemi": {"emoji": "👵", "power": "Ancient Stories", "power_val": 95, "desc": "Old wise woman. Keeper of all Zamara secrets.", "skill": "See Future"},
    "Baba Sule": {"emoji": "👴", "power": "Super Hearing", "power_val": 80, "desc": "Blind hunter. Hear enemy from 1km away.", "skill": "Hear Enemy"},
    "Chidi Tracker": {"emoji": "👣", "power": "Track Anything", "power_val": 82, "desc": "From Enugu. Fit follow any footprint, any smell.", "skill": "Find Path"},
    "Lord Shadow": {"emoji": "😈", "power": "Dark Power", "power_val": 99, "desc": "MAIN VILLAIN. Wan steal Zamarite to control Afrika.", "skill": "Shadow Blast"},
    "General Viper": {"emoji": "🐍", "power": "Snake Attack", "power_val": 86, "desc": "Commander of Shadow Army. Fast like snake.", "skill": "Venom Strike"},
    "Dr. Zero": {"emoji": "🤖", "power": "Robot Army", "power_val": 88, "desc": "Mad scientist. Dey make robot soldiers.", "skill": "Robot Summon"},
    "Kira & Kora Twins": {"emoji": "👯", "power": "Disguise", "power_val": 87, "desc": "Spy twins. Fit disguise as anybody.", "skill": "Copy Face"},
    "King Mansa": {"emoji": "🤴", "power": "Gold Army", "power_val": 90, "desc": "King of Mali. Rich, get gold army.", "skill": "Gold Shield"},
    "Queen Cleo Jr": {"emoji": "👸", "power": "Sandstorm", "power_val": 91, "desc": "Queen of Egypt. Control desert sandstorm.", "skill": "Sand Storm"},
    "Shaka Jr": {"emoji": "🛡️", "power": "Zulu Warrior", "power_val": 93, "desc": "Zulu warrior king from South Africa. Strong like lion.", "skill": "Spear Throw"},
    "Nala of Kenya": {"emoji": "🦁", "power": "Lion Control", "power_val": 89, "desc": "From Kenya. Lion tamer. Animals dey obey am.", "skill": "Lion Roar"},
}

# ============================================================
# 2. FULL 60 CHAPTERS - 11 TO 60 NOW COMPLETE
# Season 1: 1-10 done before, Season 2-6 below
# ============================================================
CHAPTERS = {
    # --- SEASON 1: AWAKENING (1-10) ---
    1: {"title": "The Stone Falls", "place": "Birnin Kebbi Farm", "char": "Mama Kemi", "story": "Ground shake. Blue stone fall from sky. Mama Kemi say na Zamarite!", "c1": "Pick the stone", "c2": "Call Mama Kemi", "reward": 20},
    2: {"title": "Enter The Valley", "place": "Hills Gate", "char": "Baba Sule", "story": "Baba Sule wey blind dey guide you through hills. 'Hills dey talk, listen!' ", "c1": "Follow drum", "c2": "Follow river", "reward": 20},
    3: {"title": "Queen Nia Welcome", "place": "Zamara Palace", "char": "Queen Nia", "story": "Palace inside valley, waterfalls everywhere. Queen say you be chosen Guardian.", "c1": "Accept mission", "c2": "Ask for training", "reward": 30},
    4: {"title": "Trial of Hills", "place": "Hill Trial Ground", "char": "Prince Zane", "story": "Zane challenge you: Climb 3 hills without rest. Pass = get Shield.", "c1": "Climb fast", "c2": "Climb steady", "reward": 30},
    5: {"title": "Trial of River", "place": "River Zam", "char": "Princess Adaeze", "story": "Adaeze say River Zam hide code. Solve am to unlock bridge.", "c1": "Swim across", "c2": "Build bridge", "reward": 30},
    6: {"title": "Sky Falcon Flight", "place": "Lagos Sky Port", "char": "Captain Tunde", "story": "Tunde fly you for Sky Falcon. Shadow soldiers dey chase una for air.", "c1": "Boost & escape", "c2": "Hide in clouds", "reward": 40},
    7: {"title": "Kofi Workshop", "place": "Ghana Lab", "char": "Kofi Engineer", "story": "Kofi need Zamarite to build sword. Puzzle: 5 stones - 1 = ?", "c1": "Answer 4", "c2": "Ask Adaeze", "reward": 40},
    8: {"title": "Healer's Secret", "place": "Sokoto Hut", "char": "Amina Healer", "story": "Amina show herb wey fit heal 100 instantly. Find am for dark forest.", "c1": "Enter forest", "c2": "Wait till morning", "reward": 30},
    9: {"title": "Shadow Attack", "place": "Valley Gate", "char": "General Viper", "story": "Viper attack gate with 100 soldiers. Valley dey shake, hills dey echo.", "c1": "Fight with sword", "c2": "Use Zamarite blast", "reward": 50},
    10: {"title": "Season 1 Finale", "place": "Zamara Valley", "char": "Queen Nia", "story": "You save valley! Queen crown you Junior Guardian. But Shadow don escape...", "c1": "Chase Shadow", "c2": "Rest & prepare", "reward": 100},
    # --- SEASON 2: THE TRIALS (11-20) ---
    11: {"title": "Trial of Fire", "place": "Fire Hills", "char": "Prince Zane", "story": "Zane light fire ring. You must jump through without fear. Brave Heart test.", "c1": "Jump fire", "c2": "Use shield", "reward": 40},
    12: {"title": "Trial of Wisdom", "place": "Mama Kemi Hut", "char": "Mama Kemi", "story": "Mama Kemi ask: 'Wetin be capital of Kebbi?' If you sabi, you be wise.", "c1": "Birnin Kebbi", "c2": "Sokoto", "reward": 40},
    13: {"title": "Trial of Darkness", "place": "Dark Cave", "char": "Baba Sule", "story": "Cave dark, no light. Baba Sule say 'Use ear, no be eye.' Listen for drum.", "c1": "Follow sound", "c2": "Light torch", "reward": 50},
    14: {"title": "Trial of Water", "place": "Waterfall", "char": "Amina Healer", "story": "Waterfall strong. Amina say swim under am to get healing herb.", "c1": "Dive under", "c2": "Climb rock", "reward": 50},
    15: {"title": "Trial of Code", "place": "Adaeze Lab", "char": "Princess Adaeze", "story": "Adaeze lock door with code: 2+2+2 = ? Hack am to enter.", "c1": "Answer 6", "c2": "Ask hint", "reward": 50},
    16: {"title": "Trial of Speed", "place": "Valley Race Track", "char": "Captain Tunde", "story": "Race Tunde for Sky Falcon track. Fastest Guardian go win Zamarite wheel.", "c1": "Race fast", "c2": "Race smart", "reward": 60},
    17: {"title": "Trial of Friends", "place": "Village Square", "char": "Chidi Tracker", "story": "Chidi lose im footprint. Help am find am. Friendship na trial too.", "c1": "Help Chidi", "c2": "Find alone", "reward": 60},
    18: {"title": "Trial of Gold", "place": "Mali Border", "char": "King Mansa", "story": "King Mansa test you: Gold or Friendship? Which one you choose?", "c1": "Choose Friendship", "c2": "Choose Gold", "reward": 70},
    19: {"title": "Trial of Lion", "place": "Kenya Savanna", "char": "Nala of Kenya", "story": "Nala bring lion. Lion dey roar. If you no fear, lion go follow you.", "c1": "Stand brave", "c2": "Run small", "reward": 70},
    20: {"title": "Season 2 Finale - Guardian Pro", "place": "Zamara Palace", "char": "Queen Nia", "story": "You pass all trials! Queen give you full Guardian Badge. You be PRO now!", "c1": "Take badge", "c2": "Thank Queen", "reward": 100},
    # --- SEASON 3: SHADOW WAR (21-30) ---
    21: {"title": "Shadow Returns", "place": "Valley Gate", "char": "Lord Shadow", "story": "Lord Shadow return with robot army. E say 'Give me Zamarite or I destroy valley!'", "c1": "Refuse & fight", "c2": "Negotiate", "reward": 60},
    22: {"title": "Viper Ambush", "place": "Forest Path", "char": "General Viper", "story": "Viper hide for forest, ambush you. Snake soldiers everywhere.", "c1": "Fight Viper", "c2": "Call Zane", "reward": 60},
    23: {"title": "Dr Zero Robots", "place": "Robot Factory", "char": "Dr. Zero", "story": "Dr Zero dey make 100 robots. You must destroy factory before e finish.", "c1": "Blast factory", "c2": "Hack robots", "reward": 70},
    24: {"title": "Twins Trick", "place": "Market", "char": "Kira & Kora Twins", "story": "Twins disguise as Queen Nia. Which one be real Queen? Look for mark.", "c1": "Check mark", "c2": "Ask secret word", "reward": 70},
    25: {"title": "Save The River", "place": "River Zam", "char": "Amina Healer", "story": "Shadow poison River Zam. If river die, valley die. Clean am fast!", "c1": "Use herb", "c2": "Use Zamarite filter", "reward": 80},
    26: {"title": "Save The Hills", "place": "Hills Top", "char": "Baba Sule", "story": "Shadow plant bomb for hills. Baba Sule hear tick-tick. Defuse am!", "c1": "Cut red wire", "c2": "Cut blue wire", "reward": 80},
    27: {"title": "Sky Battle", "place": "Sky Above Valley", "char": "Captain Tunde", "story": "Sky battle! Tunde vs Shadow planes. You be gunner for Sky Falcon.", "c1": "Shoot enemy", "c2": "Dodge & fly", "reward": 90},
    28: {"title": "Palace Defence", "place": "Zamara Palace", "char": "Queen Nia", "story": "Shadow attack palace directly. Defend Queen Nia with your life!", "c1": "Guard Queen", "c2": "Attack Shadow", "reward": 90},
    29: {"title": "The Big Fight", "place": "Valley Centre", "char": "Prince Zane", "story": "You + Zane vs Viper + Dr Zero. 2 vs 2. Winner take valley.", "c1": "Team attack", "c2": "Solo attack", "reward": 100},
    30: {"title": "Season 3 Finale - Valley Wins", "place": "Zamara Valley", "char": "Queen Nia", "story": "Shadow army run away! Valley win war! But Lord Shadow still alive...", "c1": "Celebrate", "c2": "Prepare next war", "reward": 120},
    # --- SEASON 4: 5 KINGDOMS TOUR (31-40) ---
    31: {"title": "Ghana Gold", "place": "Ghana - Accra", "char": "Kofi Engineer", "story": "Kofi take you to Ghana. Gold city, music, jollof. Need help build bridge.", "c1": "Build bridge", "c2": "Dance & build", "reward": 70},
    32: {"title": "Mali Riches", "place": "Mali - Timbuktu", "char": "King Mansa", "story": "King Mansa show you library of 1 million books. Knowledge na power.", "c1": "Read book", "c2": "Ask Mansa", "reward": 70},
    33: {"title": "Egypt Pyramids", "place": "Egypt - Cairo", "char": "Queen Cleo Jr", "story": "Pyramids tall like hills. Cleo Jr control sandstorm. Learn sand power.", "c1": "Learn sand", "c2": "Climb pyramid", "reward": 80},
    34: {"title": "Kenya Lions", "place": "Kenya - Nairobi", "char": "Nala of Kenya", "story": "Nala teach you lion language. Lion go protect you for battle.", "c1": "Talk to lion", "c2": "Feed lion", "reward": 80},
    35: {"title": "South Africa Warriors", "place": "South Africa - Durban", "char": "Shaka Jr", "story": "Shaka Jr teach Zulu dance + spear. Strongest warrior training.", "c1": "Learn spear", "c2": "Learn dance", "reward": 80},
    36: {"title": "Lagos Party & Fight", "place": "Lagos - Lekki", "char": "Captain Tunde", "story": "Lagos party! But Shadow spies dey for party. Find dem before dem attack.", "c1": "Find spies", "c2": "Enjoy party", "reward": 90},
    37: {"title": "Kano Market Mystery", "place": "Kano Market", "char": "Chidi Tracker", "story": "Market big, person lost. Chidi track footprint for market crowd.", "c1": "Follow footprint", "c2": "Ask traders", "reward": 90},
    38: {"title": "Sokoto Healing", "place": "Sokoto Caliphate", "char": "Amina Healer", "story": "Sokoto sick people need healing. Amina + you go heal 100 people.", "c1": "Heal all", "c2": "Teach healing", "reward": 90},
    39: {"title": "United Kingdoms", "place": "Zamara Palace", "char": "Queen Nia", "story": "All 5 kings meet for Zamara. Dem agree: Afrika must unite against Shadow.", "c1": "Sign treaty", "c2": "Make speech", "reward": 100},
    40: {"title": "Season 4 Finale - Afrika United", "place": "Afrika Map", "char": "Queen Nia", "story": "Afrika united! 5 kingdoms, 1 voice. Shadow go fear now!", "c1": "Celebrate unity", "c2": "Plan final war", "reward": 120},
    # --- SEASON 5: LOST ZAMARITE (41-50) ---
    41: {"title": "Stone 1 - Fire Stone", "place": "Fire Hills", "char": "Prince Zane", "story": "First lost stone dey inside fire. Only brave fit enter.", "c1": "Enter fire", "c2": "Use shield", "reward": 80},
    42: {"title": "Stone 2 - Water Stone", "place": "River Zam Deep", "char": "Amina Healer", "story": "Second stone dey under river. Dive deep, hold breath.", "c1": "Dive deep", "c2": "Use boat", "reward": 80},
    43: {"title": "Stone 3 - Wind Stone", "place": "Sky Mountain", "char": "Captain Tunde", "story": "Third stone dey for sky mountain. Fly Sky Falcon to get am.", "c1": "Fly high", "c2": "Climb mountain", "reward": 90},
    44: {"title": "Stone 4 - Earth Stone", "place": "Underground Cave", "char": "Baba Sule", "story": "Fourth stone dey underground. Baba Sule hear am dey vibrate.", "c1": "Dig down", "c2": "Follow sound", "reward": 90},
    45: {"title": "Stone 5 - Heart Stone", "place": "Queen Heart Chamber", "char": "Queen Nia", "story": "Last stone na Heart Stone. E dey inside Queen heart. Only love fit get am.", "c1": "Show love", "c2": "Ask Queen", "reward": 100},
    46: {"title": "Shadow Steals Stones", "place": "Valley Gate", "char": "Lord Shadow", "story": "Shadow steal 2 stones! Chase am before e use dem!", "c1": "Chase Shadow", "c2": "Call all kings", "reward": 100},
    47: {"title": "Battle for Stones", "place": "Desert", "char": "General Viper", "story": "Viper hold stones for desert. Fight am to collect dem back.", "c1": "Fight Viper", "c2": "Trick Viper", "reward": 110},
    48: {"title": "Dr Zero Final Robot", "place": "Robot City", "char": "Dr. Zero", "story": "Dr Zero build giant robot 100m tall! How you go beat am?", "c1": "Hack robot", "c2": "Blast core", "reward": 110},
    49: {"title": "Twins Final Trick", "place": "Mirror Hall", "char": "Kira & Kora Twins", "story": "Mirror hall - 100 copies of you. Which one be real you?", "c1": "Look for scar", "c2": "Call Mama Kemi", "reward": 120},
    50: {"title": "Season 5 Finale - All Stones Found", "place": "Zamara Valley", "char": "Queen Nia", "story": "You get all 5 stones! Zamarite complete! Power full! Final war dey come...", "c1": "Power up", "c2": "Rest for war", "reward": 150},
    # --- SEASON 6: FINAL WAR + ENDLESS (51-60) ---
    51: {"title": "Final War Begins", "place": "Valley Gate", "char": "Lord Shadow", "story": "FINAL WAR! Shadow bring all army. All kings dey here. Afrika vs Shadow.", "c1": "Lead army", "c2": "Attack Shadow", "reward": 100},
    52: {"title": "Zane vs Viper", "place": "Battlefield", "char": "Prince Zane", "story": "Zane vs Viper one-on-one. You dey coach Zane from side.", "c1": "Coach Zane", "c2": "Help Zane fight", "reward": 110},
    53: {"title": "Adaeze vs Dr Zero", "place": "Cyber Lab", "char": "Princess Adaeze", "story": "Adaeze vs Dr Zero - hacker battle. Code vs code. Who go win?", "c1": "Help hack", "c2": "Protect Adaeze", "reward": 110},
    54: {"title": "Nala Lions Attack", "place": "Savanna", "char": "Nala of Kenya", "story": "Nala bring 100 lions to battle. Lions vs robots. Who strong pass?", "c1": "Release lions", "c2": "Ride lion", "reward": 120},
    55: {"title": "Cleo Sandstorm", "place": "Desert Battle", "char": "Queen Cleo Jr", "story": "Cleo summon sandstorm to blind Shadow army. Sand everywhere!", "c1": "Use sandstorm", "c2": "Attack in storm", "reward": 120},
    56: {"title": "Mansa Gold Shield", "place": "Palace", "char": "King Mansa", "story": "Mansa use gold shield to protect palace. Shield strong like diamond.", "c1": "Hold shield", "c2": "Counter attack", "reward": 130},
    57: {"title": "Shaka Spear Final", "place": "Mountain", "char": "Shaka Jr", "story": "Shaka throw spear from mountain. Spear fly 1km to hit Shadow.", "c1": "Throw spear", "c2": "Aim for Shadow", "reward": 130},
    58: {"title": "You vs Lord Shadow", "place": "Valley Centre", "char": "Lord Shadow", "story": "FINAL! You vs Lord Shadow one-on-one. All Afrika dey watch you.", "c1": "Zamarite Blast!", "c2": "Friendship Power!", "reward": 150},
    59: {"title": "Shadow Defeated?", "place": "Valley Centre", "char": "Queen Nia", "story": "Shadow fall down. But e say 'I go return...' You go forgive am or punish am?", "c1": "Forgive Shadow", "c2": "Lock Shadow", "reward": 150},
    60: {"title": "ZAMARA FOREVER - THE END & NEW BEGINNING", "place": "Zamara Valley - Celebration", "char": "All 18 Characters", "story": "YOU WIN! All 18 characters dey celebrate. Hills, valley, river, all happy. But new adventure dey come... ENDLESS MODE ON!", "c1": "Enter Endless Mode ♾️", "c2": "Replay from Chapter 1", "reward": 200},
}

# ============================================================
# 3. SAVE SYSTEM - NEVER LOSE PROGRESS
# ============================================================
def make_save_code():
    data = {"chapter": st.session_state.chapter, "health": st.session_state.health, "score": st.session_state.score, "zamarite": st.session_state.zamarite, "hero": st.session_state.hero, "name": st.session_state.player_name}
    s = json.dumps(data)
    return base64.b64encode(s.encode()).decode()

def load_save_code(code):
    try:
        s = base64.b64decode(code.encode()).decode()
        data = json.loads(s)
        st.session_state.chapter = data["chapter"]
        st.session_state.health = data["health"]
        st.session_state.score = data["score"]
        st.session_state.zamarite = data["zamarite"]
        st.session_state.hero = data["hero"]
        st.session_state.player_name = data["name"]
        return True
    except:
        return False

if "chapter" not in st.session_state:
    st.session_state.chapter = 1
    st.session_state.health = 100
    st.session_state.score = 0
    st.session_state.zamarite = 0
    st.session_state.hero = ""
    st.session_state.player_name = ""
    st.session_state.screen = "home"

# Auto-save display in sidebar
st.sidebar.title("💾 SAVE SYSTEM")
st.sidebar.write("Your progress dey auto-save for this session. Copy Save Code to keep am forever!")
if st.session_state.player_name:
    code = make_save_code()
    st.sidebar.code(code, language="text")
    st.sidebar.caption("Copy this code. If app close, paste am for Load to continue.")

with st.sidebar.expander("📂 Load Save Code"):
    load_code = st.text_input("Paste your Save Code here")
    if st.button("Load Game"):
        if load_save_code(load_code):
            st.success("Save loaded! Welcome back!")
            st.rerun()
        else:
            st.error("Invalid code. Check am again.")

# ============================================================
# 4. SCREENS
# ============================================================

# --- HOME ---
if st.session_state.screen == "home":
    st.title("🌍 ZAMARA: Guardians of Afrika")
    st.subheader("Hidden Kingdom Inside Hills Within A Valley — FULL 60 CHAPTERS + ENDLESS")
    st.write("**Setting:** Hills like giant arms, valley for middle, River Zam, waterfalls, glowing crystals. Lord Shadow wan capture am.")
    name = st.text_input("Your Guardian Name", placeholder="e.g. Josiah", value=st.session_state.player_name)
    if name:
        st.session_state.player_name = name
    if st.button("▶️ CHOOSE YOUR CHARACTER", use_container_width=True):
        if st.session_state.player_name.strip() == "":
            st.warning("Put name first!")
        else:
            st.session_state.screen = "characters"
            st.rerun()
    st.info("💾 Save System ON — Your chapter & score no go lost if you copy Save Code.")
    st.stop()

# --- CHARACTER SELECT SCREEN ---
if st.session_state.screen == "characters":
    st.title("🦸 CHOOSE YOUR CHARACTER - All 18")
    st.write(f"Sannu {st.session_state.player_name}! Choose who you wan play as. Each get picture + power + special skill.")
    # Grid 3 columns
    char_names = list(CHARACTERS.keys())
    for i in range(0, len(char_names), 3):
        cols = st.columns(3)
        for j, col in enumerate(cols):
            if i+j < len(char_names):
                cname = char_names[i+j]
                c = CHARACTERS[cname]
                with col:
                    st.markdown(f"### {c['emoji']} {cname}")
                    st.write(f"**Power:** {c['power']}")
                    st.progress(c['power_val']/100)
                    st.write(f"Power: {c['power_val']}/100")
                    st.write(f"Skill: **{c['skill']}**")
                    st.caption(c['desc'])
                    if st.button(f"Play as {cname}", key=f"char_{cname}", use_container_width=True):
                        st.session_state.hero = cname
                        st.session_state.screen = "game"
                        st.rerun()
    if st.button("⬅️ Back"):
        st.session_state.screen = "home"
        st.rerun()
    st.stop()

# --- GAME SCREEN ---
if st.session_state.screen == "game":
    # HUD
    st.sidebar.title("🌍 ZAMARA HUD")
    hero_info = CHARACTERS.get(st.session_state.hero, {"emoji": "🦸"})
    st.sidebar.write(f"**Guardian:** {st.session_state.player_name}")
    st.sidebar.write(f"**Hero:** {hero_info['emoji']} {st.session_state.hero}")
    st.sidebar.progress(st.session_state.health/100)
    st.sidebar.write(f"❤️ Health: {st.session_state.health}")
    st.sidebar.write(f"⭐ Score: {st.session_state.score}")
    st.sidebar.write(f"💎 Zamarite: {st.session_state.zamarite}")
    st.sidebar.write(f"📖 Chapter: {st.session_state.chapter} / 60")
    if st.sidebar.button("🏥 Heal at Amina (+50 Health, -10 Score)"):
        st.session_state.health = min(100, st.session_state.health + 50)
        st.session_state.score = max(0, st.session_state.score - 10)
        st.rerun()
    if st.sidebar.button("🦸 Change Character"):
        st.session_state.screen = "characters"
        st.rerun()

    # Endless after 60
    if st.session_state.chapter > 60:
        st.balloons()
        st.title("♾️ ENDLESS MODE ON!")
        st.write("You don finish 60 chapters! Now new missions dey generate forever. You be LEGEND!")
        # Generate endless mission
        places = ["Mali Desert", "Egypt Pyramids", "Kenya Savanna", "Zamara Hills", "River Zam", "Lagos Island"]
        chars = list(CHARACTERS.keys())
        ch_place = random.choice(places)
        ch_char = random.choice(chars)
        st.info(f"Endless Mission {st.session_state.chapter}: Battle for {ch_place} with {ch_char}. Valley need you!")
        if st.button("▶️ Play Endless Mission", use_container_width=True):
            st.session_state.score += 50
            st.session_state.zamarite += 1
            st.session_state.chapter += 1
            st.rerun()
        if st.button("🔄 Replay From Chapter 1"):
            st.session_state.chapter = 1
            st.rerun()
        st.stop()

    ch = CHAPTERS[st.session_state.chapter]
    season = (st.session_state.chapter - 1)//10 + 1
    season_names = {1: "Awakening", 2: "The Trials", 3: "Shadow War", 4: "5 Kingdoms Tour", 5: "Lost Zamarite", 6: "Final War"}
    st.title(f"Chapter {st.session_state.chapter}: {ch['title']}")
    st.write(f"📍 **Place:** {ch['place']} | 👤 **With:** {ch['char']} | 🎬 **Season {season}: {season_names[season]}**")
    st.info(ch['story'])
    st.caption(f"Reward: +{ch['reward']} Score, +1 Zamarite | Your Hero Power: {CHARACTERS.get(st.session_state.hero, {}).get('skill', 'Zamarite Blast')}")

    col1, col2 = st.columns(2)
    with col1:
        if st.button(f"✅ {ch['c1']}", use_container_width=True):
            st.session_state.score += ch['reward']
            st.session_state.zamarite += 1
            st.session_state.health = min(100, st.session_state.health + 5)
            st.session_state.chapter += 1
            st.success(f"Good choice! +{ch['reward']} Score!")
            st.rerun()
    with col2:
        if st.button(f"🔥 {ch['c2']}", use_container_width=True):
            st.session_state.score += ch['reward'] - 5
            st.session_state.zamarite += 1
            st.session_state.health -= 10
            if st.session_state.health <= 0:
                st.warning("Amina carry you go hospital! Health back to 50. Guardian no dey die!")
                st.session_state.health = 50
                st.session_state.score = max(0, st.session_state.score - 10)
            st.session_state.chapter += 1
            st.rerun()

    # Progress bar for 60 chapters
    st.progress(st.session_state.chapter/60)
    st.write(f"Progress: {st.session_state.chapter}/60 Chapters | {st.session_state.chapter*100//60}% Complete")
    st.write(f"💾 **Save Code (copy am now):** `{make_save_code()}`")
