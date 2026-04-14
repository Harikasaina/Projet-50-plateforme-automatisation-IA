# app.py
import streamlit as st
import psycopg2
from psycopg2.extras import RealDictCursor
from datetime import datetime

st.set_page_config(page_title="Automation IA", layout="wide")

# CSS compacte
st.markdown("""
<style>
    .task-card {
        background: #1e1e1e;
        padding: 12px;
        border-radius: 10px;
        border: 1px solid #333;
        margin-bottom: 6px;
    }
    .badge { padding: 2px 8px; border-radius: 6px; font-size: 0.75rem; font-weight: 600; }
    .badge-wait { background: #ff4b4b33; color: #ff4b4b; }
    .badge-run  { background: #ffd00033; color: #c7a200; }
    .badge-ok   { background: #21c55e33; color: #21c55e; }
    .badge-err  { background: #77777733; color: #777777; }
    .stats-card {
        background: #1e1e1e;
        padding: 15px;
        border-radius: 10px;
        border: 1px solid #333;
        margin-bottom: 10px;
    }
    .stats-number {
        font-size: 1.8rem;
        font-weight: bold;
        color: #21c55e;
    }
    .stats-label {
        font-size: 0.8rem;
        color: #888;
        margin-top: 5px;
    }
</style>
""", unsafe_allow_html=True)


# ----------------------------
# SQL helper
# ----------------------------
def run_query(sql, params=None, fetch=None, commit=False):
    try:
        conn = psycopg2.connect(
            host="localhost",
            port=5432,
            database="automation",
            user="postgres",
            password="1234",
            cursor_factory=RealDictCursor
        )
        with conn:
            with conn.cursor() as cur:
                cur.execute(sql, params or ())
                if fetch == "all": return cur.fetchall()
                if fetch == "one": return cur.fetchone()
                if commit: conn.commit()
                return cur.rowcount
    except Exception as e:
        st.error(f"Erreur SQL : {e}")
        return None


# ----------------------------
# HEADER
# ----------------------------
st.title("Plateforme d'Automatisation Intelligente")


# ----------------------------
# STATISTIQUES
# ----------------------------
st.subheader("📊 Statistiques des tâches")

# Récupération des statistiques
stats = run_query("""
    SELECT 
        COUNT(*) as total_taches,
        COUNT(CASE WHEN statut = 'en attente' THEN 1 END) as en_attente,
        COUNT(CASE WHEN statut = 'en cours' THEN 1 END) as en_cours,
        COUNT(CASE WHEN statut = 'terminée' THEN 1 END) as terminees,
        COUNT(CASE WHEN statut = 'erreur' THEN 1 END) as erreurs,
        COUNT(CASE WHEN traite_le IS NOT NULL THEN 1 END) as traitees,
        COUNT(CASE WHEN resultat_ia IS NOT NULL THEN 1 END) as avec_resultat_ia,
        COUNT(CASE WHEN commentaire_ia IS NOT NULL THEN 1 END) as avec_commentaire_ia,
        AVG(CASE WHEN traite_le IS NOT NULL THEN EXTRACT(EPOCH FROM (traite_le - cree_le)) END) as temps_moyen_sec
    FROM taches
""", fetch="one")

if stats:
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown('<div class="stats-card">', unsafe_allow_html=True)
        st.markdown(f'<div class="stats-number">{stats["total_taches"]}</div>', unsafe_allow_html=True)
        st.markdown('<div class="stats-label">Tâches totales</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown('<div class="stats-card">', unsafe_allow_html=True)
        st.markdown(f'<div class="stats-number">{stats["avec_resultat_ia"]}</div>', unsafe_allow_html=True)
        st.markdown('<div class="stats-label">Avec résultat IA</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col2:
        st.markdown('<div class="stats-card">', unsafe_allow_html=True)
        color = "#ff4b4b" if stats["en_attente"] > 0 else "#21c55e"
        st.markdown(f'<div class="stats-number" style="color: {color}">{stats["en_attente"]}</div>', unsafe_allow_html=True)
        st.markdown('<div class="stats-label">En attente</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown('<div class="stats-card">', unsafe_allow_html=True)
        st.markdown(f'<div class="stats-number">{stats["terminees"]}</div>', unsafe_allow_html=True)
        st.markdown('<div class="stats-label">Terminées</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col3:
        st.markdown('<div class="stats-card">', unsafe_allow_html=True)
        st.markdown(f'<div class="stats-number">{stats["en_cours"]}</div>', unsafe_allow_html=True)
        st.markdown('<div class="stats-label">En cours</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown('<div class="stats-card">', unsafe_allow_html=True)
        color = "#ff4b4b" if stats["erreurs"] > 0 else "#21c55e"
        st.markdown(f'<div class="stats-number" style="color: {color}">{stats["erreurs"]}</div>', unsafe_allow_html=True)
        st.markdown('<div class="stats-label">Erreurs</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with col4:
        st.markdown('<div class="stats-card">', unsafe_allow_html=True)
        if stats["temps_moyen_sec"]:
            minutes = int(stats["temps_moyen_sec"] // 60)
            seconds = int(stats["temps_moyen_sec"] % 60)
            temps_str = f"{minutes}:{seconds:02d}"
        else:
            temps_str = "N/A"
        st.markdown(f'<div class="stats-number">{temps_str}</div>', unsafe_allow_html=True)
        st.markdown('<div class="stats-label">Temps moyen (min:sec)</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown('<div class="stats-card">', unsafe_allow_html=True)
        if stats["total_taches"] > 0:
            pourcentage = (stats["traitees"] / stats["total_taches"]) * 100
        else:
            pourcentage = 0
        st.markdown(f'<div class="stats-number">{pourcentage:.1f}%</div>', unsafe_allow_html=True)
        st.markdown('<div class="stats-label">Taux de traitement</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

# Statistiques par priorité (sous forme de graphique)
st.subheader("📈 Répartition par priorité")
priority_stats = run_query("""
    SELECT 
        priorite,
        COUNT(*) as nombre,
        ROUND(COUNT(*) * 100.0 / (SELECT COUNT(*) FROM taches), 1) as pourcentage
    FROM taches 
    GROUP BY priorite 
    ORDER BY 
        CASE priorite 
            WHEN 'haute' THEN 1
            WHEN 'moyenne' THEN 2
            WHEN 'basse' THEN 3
            ELSE 4
        END
""", fetch="all")

if priority_stats:
    cols = st.columns(len(priority_stats))
    for idx, stat in enumerate(priority_stats):
        with cols[idx]:
            # Choisir une couleur basée sur la priorité
            if stat["priorite"] == "haute":
                color = "#ff4b4b"
            elif stat["priorite"] == "moyenne":
                color = "#ffd000"
            else:
                color = "#21c55e"
                
            st.markdown(f'<div style="text-align: center; padding: 10px; background: #1e1e1e; border-radius: 10px; border: 1px solid #333;">', unsafe_allow_html=True)
            st.markdown(f'<div style="font-size: 1.5rem; font-weight: bold; color: {color};">{stat["nombre"]}</div>', unsafe_allow_html=True)
            st.markdown(f'<div style="font-size: 0.9rem; color: #888;">{stat["priorite"].capitalize()}</div>', unsafe_allow_html=True)
            st.markdown(f'<div style="font-size: 0.8rem; color: #666;">{stat["pourcentage"]}%</div>', unsafe_allow_html=True)
            st.markdown('</div>', unsafe_allow_html=True)


# ----------------------------
# LOAD DATA
# ----------------------------
rows = run_query("""
    SELECT id, titre, description, statut, priorite,
           cree_le, traite_le, resultat_ia, commentaire_ia
    FROM taches
    ORDER BY cree_le DESC
""", fetch="all")

# Reste du code inchangé...
# [Le reste de votre code existant reste identique à partir d'ici]
# ----------------------------
# SEARCH BAR
# ----------------------------
st.subheader("Recherche de tâches")
search = st.text_input("Rechercher par ID, titre, description, statut ou priorité", "")

filtered_rows = []

if rows:
    if search.strip() == "":
        filtered_rows = rows  # Rien saisi → on affiche tout
    else:
        s = search.lower()
        for r in rows:
            if (
                s in str(r["id"]).lower()
                or s in r["titre"].lower()
                or s in r["description"].lower()
                or s in r["statut"].lower()
                or s in r["priorite"].lower()
            ):
                filtered_rows.append(r)

else:
    st.warning("Aucune tâche trouvée dans la base de données.")

# --------------Refresh button
if st.button("Actualiser"):
    st.rerun()

# ----------------------------
# DISPLAY TASKS
# ----------------------------
st.subheader("Liste des tâches")

if rows and len(filtered_rows) == 0:
    st.info("Aucun résultat pour cette recherche.")

if filtered_rows:
    for row in filtered_rows:
        st.markdown('<div class="task-card">', unsafe_allow_html=True)
        col1, col2, col3 = st.columns([0.5, 4, 1])

        # ID
        with col1:
            st.markdown(f"#### {row['id']}")

        # Info
        with col2:
            st.write(f"**{row['titre']}**")
            st.caption(row["description"])

            statut_map = {
                "en attente": ("badge-wait", "En attente"),
                "en cours": ("badge-run", "En cours"),
                "terminée": ("badge-ok", "Terminée"),
                "erreur": ("badge-err", "Erreur"),
            }
            css, label = statut_map.get(row["statut"], ("badge", row["statut"]))
            st.markdown(f"<span class='badge {css}'>{label}</span>", unsafe_allow_html=True)

            st.caption(f"Priorité : {row['priorite']}")

        # Dates
        with col3:
            st.caption("Créée : " + row["cree_le"].strftime("%d/%m %H:%M"))
            st.caption("Traitée : " + (row["traite_le"].strftime("%d/%m %H:%M") if row["traite_le"] else "—"))

        # Résultat IA (cliquable)
        if row["resultat_ia"]:
            with st.expander("Résultat IA"):
                st.write(row["resultat_ia"])

        st.markdown("</div>", unsafe_allow_html=True)


# ----------------------------
# SIDEBAR CRUD
# ----------------------------
st.sidebar.title("Gestion des tâches")


# CREATE
with st.sidebar.expander("Ajouter une tâche"):
    with st.form("create_form"):
        titre = st.text_input("Titre")
        desc = st.text_area("Description")
        prior = st.selectbox("Priorité", ["basse", "moyenne", "haute"])

        if st.form_submit_button("Créer"):
            if titre.strip() and desc.strip():
                run_query("""
                    INSERT INTO taches (titre, description, priorite, statut, cree_le)
                    VALUES (%s, %s, %s, 'en attente', NOW())
                """, (titre, desc, prior), commit=True)
                st.success("Tâche créée.")
                st.rerun()


# UPDATE
with st.sidebar.expander("Modifier une tâche"):
    task_id = st.number_input("ID", min_value=1, step=1)
    task = run_query("SELECT * FROM taches WHERE id = %s", (task_id,), fetch="one")

    if task:
        with st.form("update_form"):
            t = st.text_input("Titre", task["titre"])
            d = st.text_area("Description", task["description"])
            p = st.selectbox("Priorité", ["basse","moyenne","haute"],
                             index=["basse","moyenne","haute"].index(task["priorite"]))
            s = st.selectbox("Statut", ["en attente","en cours","terminée","erreur"],
                             index=["en attente","en cours","terminée","erreur"].index(task["statut"]))
            r = st.text_area("Résultat IA", task["resultat_ia"] or "")
            c = st.text_area("Commentaire IA", task["commentaire_ia"] or "")

            if st.form_submit_button("Mettre à jour"):
                run_query("""
                    UPDATE taches SET titre=%s, description=%s, priorite=%s, statut=%s,
                    resultat_ia=%s, commentaire_ia=%s, traite_le=NOW()
                    WHERE id=%s
                """, (t, d, p, s, r, c, task_id), commit=True)
                st.success("Tâche modifiée.")
                st.rerun()


# DELETE
with st.sidebar.expander("Supprimer une tâche"):
    with st.form("delete_form"):
        delete_id = st.number_input("ID à supprimer", min_value=1, step=1)
        ok = st.form_submit_button("Supprimer")

        if ok:
            deleted = run_query(
                "DELETE FROM taches WHERE id = %s RETURNING id",
                (delete_id,), fetch="one", commit=True
            )
            if deleted:
                st.success("Tâche supprimée.")
                st.rerun()
            else:
                st.error("ID introuvable.")


st.sidebar.markdown("---")
st.sidebar.caption("By Jozu")
