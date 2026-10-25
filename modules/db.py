"""
AluBL Pro v4.4 — Database Layer (db.py)
كامل الدوال معتمدة على Decimal + Cache ذكي (آمن لكل tenant).
"""
import os
import psycopg2
from psycopg2.extras import RealDictCursor
from datetime import datetime
from decimal import Decimal
import pandas as pd
import streamlit as st

# ═══════════════════════════════════════════════════════════
# الاتصال بقاعدة البيانات
# ═══════════════════════════════════════════════════════════
DB_URL = "postgresql://postgres.hfylofbztuxqlbggyykm:AlublPro2026@aws-0-eu-north-1.pooler.supabase.com:5432/postgres"

def get_conn():
    return psycopg2.connect(DB_URL, cursor_factory=RealDictCursor)

def to_decimal(val) -> Decimal:
    try:
        return Decimal(str(val or 0))
    except Exception:
        return Decimal("0.00")

def init_db():
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute("""
                CREATE TABLE IF NOT EXISTS employees (
                    id SERIAL PRIMARY KEY, tenant_id INTEGER,
                    name VARCHAR(100), phone VARCHAR(20), role VARCHAR(50),
                    salaire DECIMAL(10, 2), date_embauche DATE, active BOOLEAN DEFAULT TRUE
                );
            """)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS salaires (
                    id SERIAL PRIMARY KEY, tenant_id INTEGER,
                    employee_name VARCHAR(100), mois VARCHAR(20),
                    montant DECIMAL(10, 2), statut VARCHAR(20), notes TEXT,
                    salaire_base DECIMAL(10, 2), heures_sup DECIMAL(10, 2),
                    taux_horaire DECIMAL(10, 2), date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                );
            """)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS attendance (
                    id SERIAL PRIMARY KEY, tenant_id INTEGER,
                    employee_name VARCHAR(100), statut VARCHAR(20),
                    date DATE DEFAULT CURRENT_DATE, notes TEXT
                );
            """)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS depenses (
                    id SERIAL PRIMARY KEY, tenant_id INTEGER,
                    categorie VARCHAR(50), description TEXT,
                    montant DECIMAL(10, 2), source VARCHAR(20),
                    date DATE DEFAULT CURRENT_DATE
                );
            """)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS paiements (
                    id SERIAL PRIMARY KEY, tenant_id INTEGER, devis_id INTEGER,
                    customer_name VARCHAR(100), montant DECIMAL(10, 2),
                    type VARCHAR(20), notes TEXT, date DATE DEFAULT CURRENT_DATE
                );
            """)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS stock (
                    id SERIAL PRIMARY KEY, tenant_id INTEGER,
                    item VARCHAR(200), unit VARCHAR(50),
                    qty DECIMAL(10, 2) DEFAULT 0,
                    price_buy DECIMAL(10, 2) DEFAULT 0,
                    price_sell DECIMAL(10, 2) DEFAULT 0
                );
            """)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS parametres (
                    id SERIAL PRIMARY KEY, tenant_id INTEGER,
                    cle VARCHAR(200), valeur TEXT
                );
            """)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS prix (
                    id SERIAL PRIMARY KEY, tenant_id INTEGER,
                    code VARCHAR(50), nom VARCHAR(100), label VARCHAR(100), prix DECIMAL(10, 2) DEFAULT 0
                );
            """)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS achats (
                    id SERIAL PRIMARY KEY, tenant_id INTEGER,
                    date DATE DEFAULT CURRENT_DATE,
                    supplier VARCHAR(100), supplier_phone VARCHAR(20),
                    invoice_no VARCHAR(50), item VARCHAR(200), unit VARCHAR(50),
                    qty DECIMAL(10, 2), price_buy DECIMAL(10, 2),
                    price_sell DECIMAL(10, 2), total_buy DECIMAL(10, 2),
                    total_sell DECIMAL(10, 2), profit DECIMAL(10, 2)
                );
            """)
            cur.execute("""
                CREATE TABLE IF NOT EXISTS travail (
                    id SERIAL PRIMARY KEY, tenant_id INTEGER, devis_id INTEGER,
                    employee VARCHAR(100), product_type VARCHAR(200),
                    L_mm DECIMAL(10, 2), H_mm DECIMAL(10, 2),
                    details TEXT, accessories TEXT, notes TEXT,
                    date DATE DEFAULT CURRENT_DATE
                );
            """)
        conn.commit()

# ═══════════════════════════════════════════════════════════
# دوال مساعدة (Helpers) — مع Cache آمن
# ═══════════════════════════════════════════════════════════
@st.cache_data(ttl=600)  # ⚡ زدنا الوقت لـ 10 دقايق باش يولي أسرع
def load_table(table_name: str, tenant_id: int = None) -> pd.DataFrame:
    with get_conn() as conn:
        with conn.cursor() as cur:
            if tenant_id:
                cur.execute(f"SELECT * FROM {table_name} WHERE tenant_id = %s;", (tenant_id,))
            else:
                cur.execute(f"SELECT * FROM {table_name};")
            rows = cur.fetchall()
            return pd.DataFrame(rows) if rows else pd.DataFrame()

def insert_row(table: str, data: dict):
    tenant_id = st.session_state.get("tenant_id") or 11
    data["tenant_id"] = tenant_id
    keys = list(data.keys())
    values = [data[k] for k in keys]
    cols = ", ".join(keys)
    placeholders = ", ".join(["%s"] * len(keys))
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(f"INSERT INTO {table} ({cols}) VALUES ({placeholders});", values)
        conn.commit()
    st.cache_data.clear()

def delete_by_id(table: str, id_val: int):
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(f"DELETE FROM {table} WHERE id = %s;", (id_val,))
        conn.commit()
    st.cache_data.clear()

# ═══════════════════════════════════════════════════════════
# دوال الموظفين
# ═══════════════════════════════════════════════════════════
def toggle_employee_active(name: str):
    with get_conn() as conn:
        with conn.cursor() as cur:
            tenant_id = st.session_state.get("tenant_id", 11)
            cur.execute("UPDATE employees SET active = CASE WHEN active = TRUE THEN FALSE ELSE TRUE END WHERE name = %s AND tenant_id = %s;", (name, tenant_id))
        conn.commit()
    st.cache_data.clear()

# ═══════════════════════════════════════════════════════════
# دوال الرواتب
# ═══════════════════════════════════════════════════════════
def add_salaire(employee_name, mois, montant, statut, notes, salaire_base=0, heures_sup=0, taux_horaire=0):
    with get_conn() as conn:
        with conn.cursor() as cur:
            tenant_id = st.session_state.get("tenant_id", 11)
            cur.execute("""
                INSERT INTO salaires (tenant_id, employee_name, mois, montant, statut, notes, salaire_base, heures_sup, taux_horaire)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s);
            """, (tenant_id, employee_name, mois, montant, statut, notes, salaire_base, heures_sup, taux_horaire))
        conn.commit()
    st.cache_data.clear()

def get_total_salaires() -> Decimal:
    with get_conn() as conn:
        with conn.cursor() as cur:
            tenant_id = st.session_state.get("tenant_id", 11)
            if tenant_id:
                cur.execute("SELECT COALESCE(SUM(montant), 0) as total FROM salaires WHERE statut = 'payé' AND tenant_id = %s;", (tenant_id,))
            else:
                cur.execute("SELECT COALESCE(SUM(montant), 0) as total FROM salaires WHERE statut = 'payé';")
            return to_decimal(cur.fetchone()["total"])

# ═══════════════════════════════════════════════════════════
# دوال الحضور
# ═══════════════════════════════════════════════════════════
def add_attendance(employee_name: str, status: str):
    with get_conn() as conn:
        with conn.cursor() as cur:
            tenant_id = st.session_state.get("tenant_id", 11)
            cur.execute("INSERT INTO attendance (tenant_id, employee_name, statut) VALUES (%s, %s, %s);", (tenant_id, employee_name, status))
        conn.commit()
    st.cache_data.clear()

def get_attendance_mois(employee_name: str, mois: str) -> dict:
    with get_conn() as conn:
        with conn.cursor() as cur:
            tenant_id = st.session_state.get("tenant_id", 11)
            if tenant_id:
                cur.execute("""
                    SELECT statut, COUNT(*) as count FROM attendance 
                    WHERE employee_name = %s AND TO_CHAR(date, 'YYYY-MM') = %s AND tenant_id = %s
                    GROUP BY statut;
                """, (employee_name, mois, tenant_id))
            else:
                cur.execute("""
                    SELECT statut, COUNT(*) as count FROM attendance 
                    WHERE employee_name = %s AND TO_CHAR(date, 'YYYY-MM') = %s
                    GROUP BY statut;
                """, (employee_name, mois))
            rows = cur.fetchall()
            res = {"present": 0, "absent": 0, "conge": 0}
            for r in rows:
                if r["statut"] in res:
                    res[r["statut"]] = r["count"]
            return res

def get_attendance_employe(employee_name: str, mois: str) -> pd.DataFrame:
    with get_conn() as conn:
        with conn.cursor() as cur:
            tenant_id = st.session_state.get("tenant_id", 11)
            if tenant_id:
                cur.execute("""
                    SELECT * FROM attendance 
                    WHERE employee_name = %s AND TO_CHAR(date, 'YYYY-MM') = %s AND tenant_id = %s
                    ORDER BY date DESC;
                """, (employee_name, mois, tenant_id))
            else:
                cur.execute("""
                    SELECT * FROM attendance 
                    WHERE employee_name = %s AND TO_CHAR(date, 'YYYY-MM') = %s
                    ORDER BY date DESC;
                """, (employee_name, mois))
            rows = cur.fetchall()
            return pd.DataFrame(rows) if rows else pd.DataFrame()

# ═══════════════════════════════════════════════════════════
# دوال المصاريف
# ═══════════════════════════════════════════════════════════
def add_depense(categorie: str, description: str, montant, source: str):
    with get_conn() as conn:
        with conn.cursor() as cur:
            tenant_id = st.session_state.get("tenant_id", 11)
            cur.execute("INSERT INTO depenses (tenant_id, categorie, description, montant, source) VALUES (%s, %s, %s, %s, %s);", (tenant_id, categorie, description, montant, source))
        conn.commit()
    st.cache_data.clear()

def get_total_depenses(source: str = None) -> Decimal:
    with get_conn() as conn:
        with conn.cursor() as cur:
            tenant_id = st.session_state.get("tenant_id", 11)
            if tenant_id and source:
                cur.execute("SELECT COALESCE(SUM(montant), 0) as total FROM depenses WHERE source = %s AND tenant_id = %s;", (source, tenant_id))
            elif tenant_id:
                cur.execute("SELECT COALESCE(SUM(montant), 0) as total FROM depenses WHERE tenant_id = %s;", (tenant_id,))
            elif source:
                cur.execute("SELECT COALESCE(SUM(montant), 0) as total FROM depenses WHERE source = %s;", (source,))
            else:
                cur.execute("SELECT COALESCE(SUM(montant), 0) as total FROM depenses;")
            return to_decimal(cur.fetchone()["total"])

def get_monthly_depenses() -> pd.DataFrame:
    with get_conn() as conn:
        with conn.cursor() as cur:
            tenant_id = st.session_state.get("tenant_id", 11)
            if tenant_id:
                cur.execute("SELECT TO_CHAR(date, 'YYYY-MM') as mois, SUM(montant) as total FROM depenses WHERE tenant_id = %s GROUP BY mois ORDER BY mois;", (tenant_id,))
            else:
                cur.execute("SELECT TO_CHAR(date, 'YYYY-MM') as mois, SUM(montant) as total FROM depenses GROUP BY mois ORDER BY mois;")
            return pd.DataFrame(cur.fetchall())

# ═══════════════════════════════════════════════════════════
# دوال الدفعات
# ═══════════════════════════════════════════════════════════
def add_paiement(devis_id: int, customer_name: str, montant, type_p: str, notes: str):
    with get_conn() as conn:
        with conn.cursor() as cur:
            tenant_id = st.session_state.get("tenant_id", 11)
            cur.execute("""
                INSERT INTO paiements (tenant_id, devis_id, customer_name, montant, type, notes)
                VALUES (%s, %s, %s, %s, %s, %s);
            """, (tenant_id, devis_id, customer_name, montant, type_p, notes))
        conn.commit()
    st.cache_data.clear()

def get_total_paiements() -> Decimal:
    with get_conn() as conn:
        with conn.cursor() as cur:
            tenant_id = st.session_state.get("tenant_id", 11)
            if tenant_id:
                cur.execute("SELECT COALESCE(SUM(montant), 0) as total FROM paiements WHERE tenant_id = %s;", (tenant_id,))
            else:
                cur.execute("SELECT COALESCE(SUM(montant), 0) as total FROM paiements;")
            return to_decimal(cur.fetchone()["total"])

def get_monthly_sales() -> pd.DataFrame:
    with get_conn() as conn:
        with conn.cursor() as cur:
            tenant_id = st.session_state.get("tenant_id", 11)
            if tenant_id:
                cur.execute("SELECT TO_CHAR(date, 'YYYY-MM') as mois, SUM(montant) as total FROM paiements WHERE tenant_id = %s GROUP BY mois ORDER BY mois;", (tenant_id,))
            else:
                cur.execute("SELECT TO_CHAR(date, 'YYYY-MM') as mois, SUM(montant) as total FROM paiements GROUP BY mois ORDER BY mois;")
            return pd.DataFrame(cur.fetchall())

# ═══════════════════════════════════════════════════════════
# دوال الإحصائيات
# ═══════════════════════════════════════════════════════════
def get_top_clients(limit: int = 5) -> pd.DataFrame:
    with get_conn() as conn:
        with conn.cursor() as cur:
            tenant_id = st.session_state.get("tenant_id", 11)
            if tenant_id:
                cur.execute(f"SELECT customer_name as client, SUM(montant) as total FROM paiements WHERE tenant_id = %s GROUP BY client ORDER BY total DESC LIMIT {limit};", (tenant_id,))
            else:
                cur.execute(f"SELECT customer_name as client, SUM(montant) as total FROM paiements GROUP BY client ORDER BY total DESC LIMIT {limit};")
            return pd.DataFrame(cur.fetchall())

def get_top_systems(limit: int = 5) -> pd.DataFrame:
    with get_conn() as conn:
        with conn.cursor() as cur:
            tenant_id = st.session_state.get("tenant_id", 11)
            cur.execute(f"SELECT system_name as system, SUM(total) as total, COUNT(*) as count FROM devis WHERE tenant_id = %s GROUP BY system_name ORDER BY total DESC LIMIT {limit};", (tenant_id,))
            return pd.DataFrame(cur.fetchall())

# ═══════════════════════════════════════════════════════════
# دوال الإعدادات
# ═══════════════════════════════════════════════════════════
def get_parametre(key: str, default: str = "") -> str:
    with get_conn() as conn:
        with conn.cursor() as cur:
            tenant_id = st.session_state.get("tenant_id", 11)
            cur.execute("SELECT valeur FROM parametres WHERE cle = %s AND tenant_id = %s;", (key, tenant_id))
            row = cur.fetchone()
            return row["valeur"] if row else default

def set_parametre(key: str, value: str):
    with get_conn() as conn:
        with conn.cursor() as cur:
            tenant_id = st.session_state.get("tenant_id", 11)
            cur.execute("SELECT id FROM parametres WHERE cle = %s AND tenant_id = %s;", (key, tenant_id))
            row = cur.fetchone()
            if row:
                cur.execute("UPDATE parametres SET valeur = %s WHERE cle = %s AND tenant_id = %s;", (value, key, tenant_id))
            else:
                cur.execute("INSERT INTO parametres (tenant_id, cle, valeur) VALUES (%s, %s, %s);", (tenant_id, key, value))
        conn.commit()
    st.cache_data.clear()

# ═══════════════════════════════════════════════════════════
# دوال الأسعار
# ═══════════════════════════════════════════════════════════
def set_prix(code: str, nom: str, prix):
    with get_conn() as conn:
        with conn.cursor() as cur:
            tenant_id = st.session_state.get("tenant_id", 11)
            cur.execute("SELECT id FROM prix WHERE label = %s AND tenant_id = %s;", (code, tenant_id))
            row = cur.fetchone()
            if row:
                cur.execute("UPDATE prix SET nom = %s, prix = %s WHERE label = %s AND tenant_id = %s;", (nom, prix, code, tenant_id))
            else:
                cur.execute("INSERT INTO prix (tenant_id, label, nom, prix) VALUES (%s, %s, %s, %s);", (tenant_id, code, nom, prix))
        conn.commit()
    st.cache_data.clear()

# ═══════════════════════════════════════════════════════════
# دوال المخزون
# ═══════════════════════════════════════════════════════════
def upsert_stock(item: str, unit: str, qty, price_buy, price_sell):
    with get_conn() as conn:
        with conn.cursor() as cur:
            tenant_id = st.session_state.get("tenant_id", 11)
            cur.execute("SELECT id, qty FROM stock WHERE item = %s AND tenant_id = %s;", (item, tenant_id))
            row = cur.fetchone()
            if row:
                new_qty = to_decimal(row["qty"]) + to_decimal(qty)
                cur.execute("UPDATE stock SET qty = %s, price_buy = %s, price_sell = %s WHERE id = %s;", (str(new_qty), price_buy, price_sell, row["id"]))
            else:
                cur.execute("INSERT INTO stock (tenant_id, item, unit, qty, price_buy, price_sell) VALUES (%s, %s, %s, %s, %s, %s);", (tenant_id, item, unit, qty, price_buy, price_sell))
        conn.commit()
    st.cache_data.clear()

# ═══════════════════════════════════════════════════════════
# النسخ الاحتياطي
# ═══════════════════════════════════════════════════════════
def backup_db() -> str:
    os.makedirs("backups", exist_ok=True)
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    tables = ["devis", "paiements", "employees", "salaires", "depenses", "stock", "achats", "travail"]
    for table in tables:
        try:
            df = load_table(table)
            if not df.empty:
                df.to_csv(f"backups/{table}_{timestamp}.csv", index=False, encoding="utf-8-sig")
        except Exception:
            pass
    return f"backups/backup_{timestamp}.csv"

def get_backups_list() -> list:
    if not os.path.exists("backups"):
        return []
    files = sorted(os.listdir("backups"), reverse=True)
    return [{"date": f} for f in files if f.endswith(".csv")]