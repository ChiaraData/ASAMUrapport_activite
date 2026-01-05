import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv("data/adherents2425_clean.csv")

# --------------------
# CONFIG PAGE
# --------------------
st.set_page_config(
    page_title="Rapport d’activité – Association sportive Aix-Marseille Université 2024-2025",
    page_icon="🏆",
    layout="wide"
)


# --------------------
# TITRE
# --------------------
st.title("🏆 Rapport d’activité – Association sportive Aix–Marseille")
st.markdown("Analyse des licenciés par **section** et par **sport**")

nb_global = len(df)
st.metric(label=" Nombre total de licenciés (Toutes sections)", value=f"{nb_global:,}".replace(",", " "))

st.divider()

# --------------------
# SÉLECTEUR DE SECTION
# --------------------
sections = sorted(df["Section"].unique())
section_choisie = st.selectbox(
    "Choisir une section",
    sections
)

df_section = df[df["Section"] == section_choisie]
# Normalisation Civilité
df_section["Civilité"] = df_section["Civilité"].str.strip()

df_section["Sexe"] = df_section["Civilité"].map({
    "M.": "Homme",
    "Mlle.": "Femme"
})
nb_total = len(df_section)
nb_hommes = len(df_section[df_section["Sexe"] == "Homme"])
nb_femmes = len(df_section[df_section["Sexe"] == "Femme"])
# --------------------
# KPIs
# --------------------
col1, col2, col3,col4 = st.columns(4)

with col1:
    st.metric(
        label="👥 Nombre total de licenciés",
        value=len(df_section)
    )

with col2:
    st.metric(
        label="👨 Hommes",
        value=nb_hommes
    )

with col3:
    st.metric(
        label="👩 Femmes",
        value=nb_femmes
    )
with col4:
    # On prépare les données pour le camembert
    sexe_counts = df_section["Sexe"].value_counts().reset_index()
    
    # Création du camembert classique
    fig_mini_pie = px.pie(
        sexe_counts, 
        names="Sexe", 
        values="count",
        color="Sexe",
        color_discrete_map={"Homme": "#1f77b4", "Femme": "#ff7f0e"}
    )
    
    # Configuration pour afficher le pourcentage au centre des parts
    fig_mini_pie.update_traces(
        textinfo='percent', 
        textposition='inside',
        textfont_size=12,
        insidetextorientation='horizontal'
    )
    
    # Mise en page compacte
    fig_mini_pie.update_layout(
        showlegend=True,
        margin=dict(t=0, b=0, l=0, r=0),
        height=100, # Hauteur ajustée pour être alignée aux metrics
    )
    
    st.plotly_chart(fig_mini_pie, use_container_width=True, config={'displayModeBar': False})
  
st.divider()

# --------------------
# GRAPH 1 : LICENCIÉS PAR SPORT
# --------------------
sport_counts = (
    df_section
    .groupby("Sport")
    .size()
    .reset_index(name="Nombre de licenciés")
    .sort_values("Nombre de licenciés", ascending=False)
)

fig_bar = px.bar(
    sport_counts,
    x="Sport",
    y="Nombre de licenciés",
    text="Nombre de licenciés",
    title=f"Répartition des licenciés par sport – {section_choisie}",
)

fig_bar.update_traces(textposition="outside")
fig_bar.update_layout(
    xaxis_title="Sport",
    yaxis_title="Nombre de licenciés",
    title_x=0.5
)

st.plotly_chart(fig_bar, use_container_width=True)

st.divider()


# --------------------
# GRAPH 2 : CAMEMBERT (OPTIONNEL MAIS RAPPORT-LIKE)
# --------------------
fig_pie = px.pie(
    sport_counts,
    names="Sport",
    values="Nombre de licenciés",
    title="Répartition (%) par sport"
)

fig_pie.update_layout(title_x=0.5)

st.plotly_chart(fig_pie, use_container_width=True)

# --------------------
# TABLEAU RÉCAPITULATIF
# --------------------
st.subheader("Tableau récapitulatif")
st.dataframe(
    sport_counts,
    use_container_width=True
)

st.divider()
st.subheader("💡 Analyses Complémentaires")

col_admin, col_fid = st.columns(2)

with col_admin:
    # 1. État des dossiers
    etat_counts = df_section["État"].value_counts().reset_index()
    fig_etat = px.bar(
        etat_counts,
        x="count",
        y="État",
        orientation='h',
        title="Suivi administratif (Paiements/Licences)",
        labels={'count': 'Nombre', 'État': ''},
        color="État",
        color_discrete_sequence=px.colors.qualitative.Pastel
    )
    fig_etat.update_layout(showlegend=False, height=300)
    st.plotly_chart(fig_etat, use_container_width=True)

with col_fid:
    # 2. Fidélisation (Nouveaux vs Anciens)
    # On remplace les valeurs pour plus de clarté
    fid_df = df_section["Nouvelle"].fillna("Non renseigné").replace({"oui": "Nouveau", "non": "Ancien"})
    fid_counts = fid_df.value_counts().reset_index()
    
    fig_fid = px.pie(
        fid_counts,
        names="Nouvelle",
        values="count",
        hole=0.5,
        title="Taux de nouveaux adhérents",
        color_discrete_sequence=["#2ECC71", "#3498DB", "#95A5A6"]
    )
    fig_fid.update_layout(height=300, margin=dict(t=50, b=0))
    st.plotly_chart(fig_fid, use_container_width=True)

# 3. Optionnel : Top Fédérations (si il y a des données)
feds = df_section["Autres licences"].dropna()
if not feds.empty:
    st.write("---")
    fed_counts = feds.value_counts().head(10).reset_index()
    fig_fed = px.bar(
        fed_counts,
        x="Autres licences",
        y="count",
        title="Top 10 des Fédérations Civiles représentées",
        labels={'count': 'Nombre de licenciés', 'Autres licences': 'Fédération'}
    )
    st.plotly_chart(fig_fed, use_container_width=True)
# --------------------
# FOOTER
# --------------------
st.markdown("---")
st.caption("Rapport généré automatiquement avec Python & Streamlit")

