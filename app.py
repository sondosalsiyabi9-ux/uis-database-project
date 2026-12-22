import sqlite3
from flask import Flask, render_template_string

app = Flask(__name__)
DB = "uis.db"

SCHEMA = """
DROP VIEW IF EXISTS vw_class_directory;
DROP TABLE IF EXISTS classes;
DROP TABLE IF EXISTS teachers;

CREATE TABLE teachers (
    teacher_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    subject TEXT NOT NULL,
    phone TEXT,
    salary REAL
);
CREATE TABLE classes (
    class_id INTEGER PRIMARY KEY,
    class_name TEXT NOT NULL,
    room TEXT NOT NULL,
    teacher_id INTEGER NOT NULL REFERENCES teachers(teacher_id)
);
INSERT INTO teachers VALUES
    (1, 'Sara Thomas', 'Mathematics', '90000011', 850),
    (2, 'Ahmed Nasser', 'English', '90000012', 820),
    (3, 'Meera Das', 'Science', '90000013', 800);
INSERT INTO classes VALUES
    (1, 'Grade 10A', 'R101', 1),
    (2, 'Grade 11A', 'R202', 2),
    (3, 'Grade 12A', 'R303', 3);

CREATE VIEW vw_class_directory AS
SELECT c.class_name, c.room, t.name AS teacher, t.subject
FROM classes c JOIN teachers t ON t.teacher_id = c.teacher_id;
"""

PAGE = """
<h2>United International Schools - Class Directory</h2>
<table border="1" cellpadding="6">
<tr><th>Class</th><th>Room</th><th>Teacher</th><th>Subject</th></tr>
{% for r in rows %}
<tr><td>{{ r[0] }}</td><td>{{ r[1] }}</td><td>{{ r[2] }}</td><td>{{ r[3] }}</td></tr>
{% endfor %}
</table>
"""

def query(sql):
    con = sqlite3.connect(DB)
    rows = con.execute(sql).fetchall()
    con.close()
    return rows

def init_db():
    con = sqlite3.connect(DB)
    con.executescript(SCHEMA)
    con.commit()
    con.close()

@app.route("/")
def home():
    return render_template_string(PAGE, rows=query("SELECT * FROM vw_class_directory"))

if __name__ == "__main__":
    init_db()
    for name in ("teachers", "classes", "vw_class_directory"):
        print("\nSELECT * FROM " + name)
        for row in query("SELECT * FROM " + name):
            print(row)
    app.run()