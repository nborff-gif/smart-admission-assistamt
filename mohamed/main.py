import sqlite3
import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Smart Admission Assistant API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# تعديل السطر 16 ليصبح صحيحاً بنسبة 100%
BASE_DIR = os.path.dirname(os.path.abspath(file))
DB_PATH = os.path.join(BASE_DIR, "admission.db")

def auto_init_db():
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS results (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_name TEXT NOT NULL,
                percentage REAL NOT NULL,
                status TEXT NOT NULL,
                college TEXT NOT NULL
            )
        ''')
        cursor.execute("SELECT COUNT(*) FROM results")
        if cursor.fetchone()[0] == 0:
            test_data = [
                ("محمد حسن عوض", 95.5, "مقبول آلياً", "كلية علوم الحاسب وتقنية المعلومات"),
                ("أحمد علي العتيبي", 88.2, "مقبول آلياً", "كلية الهندسة"),
                ("سارة عبد الله الشمري", 92.4, "مقبول آلياً", "كلية الطب البشري"),
                ("خالد وليد قحطاني", 84.0, "في قائمة الانتظار", "كلية إدارة الأعمال"),
                ("فاطمة عمر باوزير", 97.1, "مقبول آلياً", "كلية علوم الحاسب وتقنية المعلومات")
            ]
            cursor.executemany('''
                INSERT INTO results (student_name, percentage, status, college) 
                VALUES (?, ?, ?, ?)
            ''', test_data)
            conn.commit()
        conn.close()
    except Exception as e:
        print(f"DB Error: {e}")

auto_init_db()

@app.get("/")
def home():
    return {"message": "السيرفر يعمل بنجاح"}

@app.get("/admission/results/")
def get_admission_results():
    try:
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        cursor.execute("SELECT id, student_name, percentage, status, college FROM results")
        rows = cursor.fetchall()
        conn.close()
        
        results_list = []
        for row in rows:
            results_list.append({
                "student_id": row[0],
                "student_name": row[1],
                "weighted_average": row[2],
                "status": row[3],
                "program": row[4]
            })
        return results_list
    except Exception as e:
        return {"error": str(e)}