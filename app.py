# 
import streamlit as st
from frontend import show_humanoid
from backend import (setup_db, get_questions, add_question, edit_question,
                     delete_question, check, save_answers, get_answers, get_welcome)

setup_db()
TYPES = ["name", "email", "phone", "address", "text", "detail"]


def restart():
    st.session_state.questions = get_questions()
    st.session_state.number = 0
    st.session_state.answers = []
    st.session_state.message = ""
    st.session_state.wrong = ""
    st.session_state.confirm = None
    st.session_state.saved_id = None


if "number" not in st.session_state:
    restart()

if "turn" not in st.session_state:
    st.session_state.turn = 0
    st.session_state.started = False

page = st.sidebar.radio("Page", ["Interview", "Admin"])

if page == "Admin":
    st.title("Admin")
    password = st.text_input("Password", type="password")
    if password != st.secrets["admin_password"]:
        st.info("Enter the admin password.")
        st.stop()
    for qid, text, instruction, qtype in get_questions():
        with st.expander(text):
            with st.form("edit" + str(qid)):
                new_text = st.text_input("Question", text)
                new_ins = st.text_input("Instruction", instruction)
                new_type = st.selectbox("Answer type", TYPES, TYPES.index(qtype))
                if st.form_submit_button("Save changes") and new_text.strip():
                    edit_question(qid, new_text, new_ins, new_type)
                    st.rerun()
            if st.button("Delete", key="del" + str(qid)):
                delete_question(qid)
                st.rerun()

    st.subheader("Add a question")
    with st.form("add", clear_on_submit=True):
        text = st.text_input("Question")
        instruction = st.text_input("Instruction")
        qtype = st.selectbox("Answer type", TYPES)
        if st.form_submit_button("Add") and text.strip():
            add_question(text, instruction, qtype)
            st.rerun()

    st.subheader("Saved answers")
    st.table([{"ID": r[0], "Question": r[1], "Answer": r[2], "First wrong answer": r[3]}
              for r in get_answers()])
    st.caption("Question changes apply from the next interview.")

else:
    s = st.session_state
    questions = s.questions

    if not s.started:
        st.title("Add your details")
        if st.button("Start filling details"):
            s.started = True
            st.rerun()

    elif s.number < len(questions):
        qid, text, instruction, qtype = questions[s.number]
        spoken = s.message or text
        if s.number == 0 and not s.message:
            spoken = get_welcome() + " " + text
        show_humanoid(spoken, s.turn)
        st.caption(instruction)

        with st.form("answer" + str(s.number), clear_on_submit=False):
            value = st.text_input("Your answer").strip()
            clicked = st.form_submit_button("Submit")

        if clicked:
            s.turn += 1
            result = check(qtype, value)

            if result == "confirm" and value == s.confirm:
                result = "ok"

            if result == "ok":
                s.answers.append((text, qtype, value, s.wrong))
                s.number += 1
                s.message = ""
                s.wrong = ""
                s.confirm = None
            elif result == "confirm":
                s.confirm = value
                s.message = "That looks unusual. If it is correct, submit it again."
            else:
                s.wrong = value
                # s.message = "Your answer is " + result + ". " + instruction.rstrip(".")  + text
                s.message = "Your answer is " + result + ". " + text + " " + instruction

            st.rerun()

    else:
        if not s.answers:
            show_humanoid("There are no questions yet.")
        else:
            if s.saved_id is None:
                s.saved_id = save_answers(s.answers)
            show_humanoid("Thank you. Your details are saved.")
            st.success("Candidate ID: " + str(s.saved_id))
        st.button("Start new interview", on_click=restart)