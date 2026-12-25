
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
        add_question("What is your full name?", "Use letters only. Type your first, middle (if any) and last name, separated by spaces.", "name")
        add_question("What is your email ID?", "Example: anu@gmail.com", "email")
        add_question("What is your phone number?", "10 digit mobile number.", "phone")
        add_question("What is your address?", "House, street, city and PIN code.", "address")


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



def check(qtype, value):
    value = value.strip()
    if value == "":
        return "missing"

    if qtype == "name":
        if not value.replace(" ", "").replace(".", "").isalpha():
            return "wrong"

    elif qtype == "email":
        if not re.fullmatch(r"[\w.+-]+@[\w-]+(\.[\w-]+)+", value):
            return "wrong"
        if run("select 1 from answer where type = 'email' and lower(answer) = ?",
               (value.lower(),)):
            return "already registered"
        if value.endswith("@gmial.com") or value.startswith("test@"):
            return "confirm"

    elif qtype == "phone":
        if not re.fullmatch(r"[6-9][0-9]{9}", value):
            return "wrong"

    elif qtype == "address":
        if "," not in value:
            return "incomplete"
        if not re.search(r"[0-9]{6}", value):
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
