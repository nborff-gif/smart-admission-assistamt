import sqlite3

def init_db():
    # إنشاء اتصال بملف قاعدة البيانات (سيتم إنشاؤه تلقائياً إذا لم يكن موجوداً)
    conn = sqlite3.connect('admission.db')
    cursor = conn.cursor()
    
    # إنشاء جدول النتائج
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_name TEXT NOT NULL,
            percentage REAL NOT NULL,
            status TEXT NOT NULL,
            college TEXT NOT NULL
        )
    ''')
    
    # إضافة بيانات تجريبية فقط إذا كان الجدول فارغاً تماماً
    cursor.execute("SELECT COUNT(*) FROM results")
    if cursor.fetchone()[0] == 0:
        cursor.execute("INSERT INTO results (student_name, percentage, status, college) VALUES ('محمد حسن', 85.5, 'مقبول', 'كلية تكنولوجيا المعلومات')")
        cursor.execute("INSERT INTO results (student_name, percentage, status, college) VALUES ('أحمد علي', 91.0, 'مقبول', 'كلية علوم الحاسوب')")
        conn.commit()
        
    conn.close()

# تشغيل الدالة لتهيئة القاعدة لأول مرة
if __name__ ==  "__main__":
    init_db()
    print("تم إنشاء قاعدة البيانات وإضافة البيانات التجريبية بنجاح!")
    import sqlite3

def init_db():
    # إنشاء أو فتح الاتصال بملف قاعدة البيانات
    conn = sqlite3.connect('admission.db')
    cursor = conn.cursor()
    
    # 1. إنشاء جدول البرامج/التخصصات أولاً
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS programs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
    ''')
    
    # 2. إنشاء جدول الطلاب وربطه بجدول البرامج
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            accepted_program_id INTEGER,
            FOREIGN KEY (accepted_program_id) REFERENCES programs (id)
        )
    ''')
    
    # 3. إضافة البيانات التجريبية فقط إذا كان جدول البرامج فارغاً
    cursor.execute("SELECT COUNT(*) FROM programs")
    if cursor.fetchone()[0] == 0:
        # إضافة تخصصات تجريبية
        cursor.execute("INSERT INTO programs (name) VALUES ('كلية تكنولوجيا المعلومات')")
        cursor.execute("INSERT INTO programs (name) VALUES ('كلية علوم الحاسوب')")
        
        # إضافة طلاب تجريبيين وربطهم بالتخصصات (1 يعني الكلية الأولى، و 2 الكلية الثانية)
        cursor.execute("INSERT INTO students (name, accepted_program_id) VALUES ('محمد حسن عواد', 1)")
        cursor.execute("INSERT INTO students (name, accepted_program_id) VALUES ('أحمد علي', 2)")
        cursor.execute("INSERT INTO students (name, accepted_program_id) VALUES ('خالد محمود', NULL)") # طالب لم يوزع بعد
        
        conn.commit()
        print("تم إنشاء الجداول بنجاح وضخ البيانات التجريبية!")
    else:
        print("قاعدة البيانات موجودة مسبقاً وبها بيانات.")
        
    conn.close()

# تشغيل الدالة لتهيئة القاعدة لأول مرة عند تشغيل هذا الملف
if __name__ == "__main__":
    init_db()