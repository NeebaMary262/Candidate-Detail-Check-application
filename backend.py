import csv
import re
import sqlite3

DB = "database.db"


def run(sql, values=()):
    con = sqlite3.connect(DB)
    rows = con.execute(sql, values).fetchall()
    con.commit()
    con.close()
    return rows


def setup_db():
    old = run("select name from sqlite_master where name = 'question'")
    run("create table if not exists question "
        "(id integer primary key autoincrement, text text, instruction text, type text)")
    run("create table if not exists candidate "
        "(id integer primary key autoincrement, time text default current_timestamp)")
    run("create table if not exists answer "
        "(candidate_id integer, question text, type text, answer text, first_wrong text)")

    if not old:
        add_question("What is your full name?", "First name and last name. Middle name is optional.", "name")
        add_question("What is your email ID?", "Example: anu@gmail.com.", "email")
        add_question("What is your phone number?", "Start with +91, then 10 digits.", "phone")
        add_question("What is your address?", "House and street (optional), City, PIN code. Use commas.", "address")


def get_questions():
    return run("select id, text, instruction, type from question order by id")


def add_question(text, instruction, qtype):
    run("insert into question (text, instruction, type) values (?, ?, ?)",
        (text, instruction, qtype))


def edit_question(qid, text, instruction, qtype):
    run("update question set text = ?, instruction = ?, type = ? where id = ?",
        (text, instruction, qtype, qid))


def delete_question(qid):
    run("delete from question where id = ?", (qid,))


# read the India Post file one time
def load_pins():
    pins = {}
    with open("pincode.csv", encoding="utf-8", errors="ignore") as f:
        for row in csv.DictReader(f):
            row = {k.lower(): v for k, v in row.items()}
            office = re.sub(r"\s*\b[HSB]\.?O\.?$", "", row["officename"], flags=re.I)
            places = pins.setdefault(row["pincode"], set())
            places.add(office.strip().lower())
            places.add(row["district"].strip().lower())
    return pins


PINS = load_pins()


def check(qtype, value):
    value = value.strip()
    if value == "":
        return "missing"

    if qtype == "name":
        parts = value.split()
        for part in parts:
            if not part.replace(".", "").replace("'", "").replace("-", "").isalpha():
                return "wrong"
        if len(value.replace(".", "").replace(" ", "")) < 2:
            return "incomplete"
        if len(parts) < 2:
            return "confirm"

    elif qtype == "email":
        if ".." in value or not re.fullmatch(r"[\w.+-]+@[\w-]+(\.[\w-]+)*\.[A-Za-z]{2,}", value):
            return "wrong"
        if run("select 1 from answer where type = 'email' and lower(answer) = ?",
               (value.lower(),)):
            return "already registered"
<<<<<<< HEAD
        if value.endswith("@gmial.com") or value.startswith("test@"):
            return "confirm"
=======
       
        if value.lower().endswith(("@gmial.com", "@gmai.com", "@gmail.co", "@yaho.com", "@hotmial.com")) or value.lower().startswith("test@"):
              return "confirm"
>>>>>>> d87e0b0 (Remove local data)

   
    elif qtype == "phone":
        number = value.replace(" ", "")
        if number.startswith("+91"):
            number = number[3:]
        if not re.fullmatch(r"[6-9][0-9]{9}", number):
            return "wrong"
        if len(set(number)) == 1:
            return "wrong"

    elif qtype == "address":
        parts = [p.strip() for p in value.split(",") if p.strip()]
        if len(parts) < 2:
            return "incomplete"
        city = parts[-2].lower()
        pin = parts[-1].replace(" ", "")
        if pin not in PINS:
            return "wrong"
        if city not in PINS[pin]:
            return "confirm"

    elif qtype == "detail":
        if len(value.split()) < 5:
            return "incomplete"

    return "ok"


def save_answers(answers):
    con = sqlite3.connect(DB)
    cid = con.execute("insert into candidate default values").lastrowid
    for row in answers:
        con.execute("insert into answer values (?, ?, ?, ?, ?)", (cid,) + row)
    con.commit()
    con.close()
    return cid


def get_answers():
    return run("select candidate_id, question, answer, first_wrong from answer")
<<<<<<< HEAD
=======
def get_welcome():
    return ("Welcome to your HR interview. It is lovely to meet you. "
            "Please relax and answer a few simple questions.")
>>>>>>> d87e0b0 (Remove local data)
