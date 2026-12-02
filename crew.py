import streamlit as st

st.title("Crew Pengelola AutoPass Ticket")
st.write("Daftar pengurus di balik aplikasi pemesanan tiket konser.")
st.divider()

# Data daftar crew
daftar_crew = [
    {
        "nama": "Raisya",
        "peran": "Leader",
        "instagram": "@seinryuu"
    },
    {
        "nama": "Aisyah",
        "peran": "Editing",
        "instagram": "@qnt.syah"
    },
    {
        "nama": "Radisti",
        "peran": "Editing",
        "instagram": "@radistti"
    },
    {
        "nama": "Haikal",
        "peran": "Editing",
        "instagram": "@hhaikalll._"
    },
]


cols = st.columns(2)

for index, crew in enumerate(daftar_crew):
    with cols[index % 2]:
        with st.container(border=True):
            st.subheader(f"👤 {crew['nama']}")
            st.caption(f"**Role:** {crew['peran']}")
            st.markdown(f"📱 Instagram: `{crew['instagram']}`")