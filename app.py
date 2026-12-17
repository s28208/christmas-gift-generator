import random
import streamlit as st

st.set_page_config(page_title="Pod choinkę", page_icon="🎄")
gifts = {
    "Dla bliskiej osoby": [
        (5, "💌 List pod choinkę", "Opisz trzy wspólne chwile, do których lubisz wracać."),
        (10, "✨ Słoik wspomnień", "Włóż do słoika 12 karteczek, po jednej na każdy miesiąc."),
        (35, "📷 Album z podpisami", "Wydrukuj ulubione zdjęcia i dodaj zabawne podpisy."),
        (75, "🍝 Włoski wieczór", "Przygotuj domową kolację i zaproszenie z menu.")],
    "Dla przyjaciela lub przyjaciółki": [
        (5, "🎧 Świąteczna playlista", "Ułóż listę waszych hitów i zapisz link na kartce."),
        (10, "🎟️ Kupony na wspólne wypady", "Zrób trzy bilety na spacer, wieczór gier i domowe kino."),
        (30, "🍿 Pudełko kinowe", "Zapakuj popcorn, czekoladę i listę filmów do wyboru."),
        (65, "🎲 Wieczór z planszówką", "Wybierz grę karcianą i dołącz zaproszenie na pierwszą rozgrywkę.")],
    "Na firmowe Mikołajki": [
        (5, "🍫 Czekolada z życzeniami", "Zrób papierową obwolutę z imieniem i krótkimi życzeniami."),
        (10, "🍊 Pachnące święta", "Udekoruj pomarańczę goździkami i przewiąż wstążką."),
        (25, "☕ Zestaw na zimową przerwę", "Połącz herbatę z pierniczkami i laską cynamonu."),
        (55, "🌱 Zieleń na biurko", "Wybierz małą roślinę w doniczce i dodaj kartkę z instrukcją podlewania.")]
}

def draw(person, budget, last=None):
    return random.choice([g for g in gifts[person] if g[0] <= budget and g != last])

st.markdown("""<div style="background:#103e34;color:#fff7e2;border-radius:22px;padding:32px;text-align:center">
<div style="color:#f3cf85;letter-spacing:5px">✦ &nbsp; WESOŁYCH ŚWIĄT &nbsp; ✦</div>
<div style="font: bold 42px Georgia;margin:14px 0">Pod choinkę 🎄</div>
Znajdź pomysł na prezent w swoim budżecie.</div>""", unsafe_allow_html=True)
st.write("")
who = st.selectbox("Dla kogo szukasz prezentu?", list(gifts))
limit = st.slider("Budżet (zł)", 10, 100, 50, 5)
st.caption("Kwoty są orientacyjne. Część pomysłów zakłada użycie materiałów, które masz w domu.")
if st.session_state.get("filters") != (who, limit):
    st.session_state.filters = (who, limit)
    st.session_state.gift = None
if st.button("🎁 Losuj prezent" if not st.session_state.gift else "🎁 Pokaż inny pomysł", type="primary", use_container_width=True):
    st.session_state.gift = draw(who, limit, st.session_state.gift)
    st.snow()
if st.session_state.gift:
    price, title, tip = st.session_state.gift
    with st.container(border=True):
        st.subheader(title)
        st.write(tip)
        st.success(f"Szacowany koszt · {price} zł")
