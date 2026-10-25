"""Test Supabase Connection."""
import psycopg2
from psycopg2.extras import RealDictCursor

# ⚠️ حط الـ DB_URL تاعك هنا (كيما اللي في db.py)
DB_URL = "postgresql://postgres.hfylofbztuxqlbggyykm:AlublPro2026@aws-0-eu-north-1.pooler.supabase.com:5432/postgres"

def test_connection():
    print("🔄 جاري الاتصال بـ Supabase...")
    try:
        # 1. جرب الاتصال
        conn = psycopg2.connect(DB_URL, cursor_factory=RealDictCursor, connect_timeout=10)
        cur = conn.cursor()
        print("✅ الاتصال بـ Supabase نجح!")
        
        # 2. جرب استعلام بسيط
        cur.execute("SELECT 1 AS test;")
        result = cur.fetchone()
        print(f"✅ الاستعلام خدم: {result}")
        
        # 3. جرب تقرا من جدول tenants
        cur.execute("SELECT COUNT(*) AS count FROM tenants;")
        count = cur.fetchone()["count"]
        print(f"✅ جدول tenants فيه {count} سطر.")
        
        # 4. جرب تقرا من جدول prix
        cur.execute("SELECT COUNT(*) AS count FROM prix;")
        count = cur.fetchone()["count"]
        print(f"✅ جدول prix فيه {count} سطر.")
        
        conn.close()
        print("🎉 كلشي يخدم مزيان! Supabase راهو 100%.")
        
    except psycopg2.OperationalError as e:
        print(f"❌ مشكل في الاتصال: {e}")
        print("💡 يمكن Supabase راهم في صيانة، ولا الـ DB_URL غالط.")
    except psycopg2.errors.UndefinedTable as e:
        print(f"❌ الجدول ما كاينش: {e}")
        print("💡 يمكن الجدول تمسح، ولا الإسم غالط.")
    except Exception as e:
        print(f"❌ مشكل آخر: {e}")

if __name__ == "__main__":
    test_connection()