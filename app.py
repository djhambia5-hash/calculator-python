import streamlit as st

st.set_page_config(page_title="Advanced Calculator", layout="centered")

# ---------------- SESSION STATE ----------------
if "display" not in st.session_state:
    st.session_state.display = ""

if "history" not in st.session_state:
    st.session_state.history = []

# ---------------- TITLE ----------------
st.title("🧮 Advanced Calculator")

# ---------------- DISPLAY (Like Real Calculator Screen) ----------------
display_placeholder = st.empty()

display_placeholder.markdown(
    f"""
    <div style="
        background-color: black;
        color: white;
        padding: 25px;
        font-size: 40px;
        text-align: right;
        border-radius: 15px;
        margin-bottom: 20px;
        min-height: 80px;">
        {st.session_state.display if st.session_state.display else "0"}
    </div>
    """,
    unsafe_allow_html=True
)

# ---------------- BUTTON FUNCTION ----------------
def press(value):
    if value == "C":
        st.session_state.display = ""

    elif value == "=":
        try:
            expression = (
                st.session_state.display
                .replace("÷", "/")
                .replace("×", "*")
                .replace("−", "-")
                .replace("＋", "+")
            )
            result = eval(expression)
            st.session_state.history.append(
                f"{st.session_state.display} = {result}"
            )
            st.session_state.display = str(result)
        except ZeroDivisionError:
            st.session_state.display = "Error"
        except:
            st.session_state.display = "Error"

    else:
        st.session_state.display += value


# ---------------- BUTTON LAYOUT ----------------
buttons = [
    ["C", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "−"],
    ["1", "2", "3", "＋"],
    ["0", ".", "="]
]

symbol_map = {
    "÷": "/",
    "×": "*",
    "−": "-",
    "＋": "+"
}

for row in buttons:
    cols = st.columns(len(row))
    for i, btn in enumerate(row):
        cols[i].button(
            btn,
            use_container_width=True,
            on_click=press,
            args=(symbol_map.get(btn, btn),)
        )

# ---------------- HISTORY ----------------
st.markdown("---")
st.subheader("📜 History")

if st.session_state.history:
    for item in st.session_state.history:
        st.write(item)
else:
    st.write("No history available.")

if st.button("Clear History"):
    st.session_state.history.clear()
    st.success("History cleared successfully.")