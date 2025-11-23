import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Sondage Entretien Routes", layout="wide")

# Stockage des données
if "evaluations_route" not in st.session_state:
    st.session_state["evaluations_route"] = []

if "comments_route" not in st.session_state:
    st.session_state["comments_route"] = []

# ----------------------------
st.title("🛣️ Sondage : Besoins d'entretien des routes")
st.write("Merci de donner votre avis sur l'état et le besoin d'entretien d'une route.")

# ----------------------------
st.subheader("👤 Informations")
nom_participant = st.text_input("Votre nom")
route = st.text_input("Nom ou zone de la route")
commentaire = st.text_area("Votre commentaire")

# ----------------------------
st.subheader("📊 Évaluation des critères (0 = faible / mauvais, 100 = excellent / urgent)")
etat = st.slider("État général de la route", 0,100,50)
degradations = st.slider("Présence de nids-de-poule / dégradations", 0,100,50)
securite = st.slider("Sécurité pour les usagers",0,100,50)
accessibilite = st.slider("Accessibilité / fluidité du trafic",0,100,50)
besoin_refection = st.slider("Besoin de réfection urgente",0,100,50)

# ----------------------------
def all_filled():
    return nom_participant.strip() != "" and route.strip() != "" and commentaire.strip() != ""

if st.button("📩 Soumettre l'évaluation"):
    if not all_filled():
        st.error("⚠️ Tous les champs doivent être remplis, y compris le commentaire.")
    else:
        # Score global : moyenne de tous les critères inversés si nécessaire
        satisfaction = (etat + (100 - degradations) + securite + accessibilite + (100 - besoin_refection))/5

        st.session_state["evaluations_route"].append({
            "Nom": nom_participant,
            "Route": route,
            "État": etat,
            "Dégradations": degradations,
            "Sécurité": securite,
            "Accessibilité": accessibilite,
            "BesoinRéfection": besoin_refection,
            "SatisfactionGlobale": satisfaction
        })

        st.session_state["comments_route"].append({
            "Nom": nom_participant,
            "Commentaire": commentaire
        })

        st.success("✔ Évaluation enregistrée !")

# ----------------------------
st.subheader("📈 Satisfaction globale des routes")
if len(st.session_state["evaluations_route"]) > 0:
    satisfactions = [d["SatisfactionGlobale"] for d in st.session_state["evaluations_route"]]
    satisfaction_globale = sum(satisfactions)/len(satisfactions)

    fig, ax = plt.subplots(figsize=(3,3))
    labels = ["Satisfaction Globale", "Reste"]
    values = [satisfaction_globale, 100 - satisfaction_globale]
    ax.pie(values, labels=labels, autopct="%1.1f%%", startangle=90)
    ax.set_title("Satisfaction Globale", fontsize=12)
    st.pyplot(fig)
else:
    st.info("Aucune évaluation disponible.")

# ----------------------------
st.subheader("💬 Commentaires des participants")
if len(st.session_state["comments_route"]) > 0:
    df_comments = pd.DataFrame(st.session_state["comments_route"])
    st.table(df_comments)
else:
    st.info("Aucun commentaire enregistré.")
