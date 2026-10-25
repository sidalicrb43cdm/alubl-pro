"""AluBL Pro — Pages Router (خفيف)."""
import streamlit as st
from views.dashboard import render_dashboard
from views.bon_devis import render_bon_devis
from views.paiements import render_paiements
from views.employes import render_employes
from views.salaires import render_salaires
from views.stock import render_stock
from views.parametres import render_parametres
from views.bon_achat import render_bon_achat
from views.ordre_fabrication import render_ordre_fabrication
from views.comptabilite import render_comptabilite
from views.comptabilite_avancee import render_comptabilite_avancee
from views.rapports import render_rapports
from views.analyses import render_analyses
from views.database import render_database
from views.depenses import render_depenses
from views.planning import render_planning

def render_page(page: str):
    if page == "📊 Dashboard":
        render_dashboard()
    elif page == "📈 Rapports":
        render_rapports()
    elif page == "📊 Analyses":
        render_analyses()
    elif page == "🏦 Comptabilité avancée":
        render_comptabilite_avancee()
    elif page == "📅 Planning":
        render_planning()
    elif page == "📋 Bon Devis":
        render_bon_devis()
    elif page == "🏭 Ordre de Fabrication":
        render_ordre_fabrication()
    elif page == "🛒 Bon Achat":
        render_bon_achat()
    elif page == "📦 المخزون":
        render_stock()
    elif page == "💵 Paiements":
        render_paiements()
    elif page == "📉 Dépenses":
        render_depenses()
    elif page == "💰 Comptabilité":
        render_comptabilite()
    elif page == "💵 Salaires":
        render_salaires()
    elif page == "👥 Employés":
        render_employes()
    elif page == "⚙️ Paramètres":
        render_parametres()
    elif page == "📊 قاعدة البيانات":
        render_database()
    else:
        st.info("الصفحة راهي في طور التطوير.")