import streamlit as st
import math
import random

st.set_page_config(page_title="iPhone Style Calculator", layout="wide")

# --- Session State ---
if 'expression' not in st.session_state:
    st.session_state.expression = ""
if 'memory' not in st.session_state:
    st.session_state.memory = 0
if 'mode' not in st.session_state:
    st.session_state.mode = "Standard"

# --- Utility Functions ---
def fix_symbol(key):
    return {"÷": "/", "×": "*", "−": "-"}.get(key, key)

def calculate(expr):
    try:
        return str(eval(expr))
    except:
        return "Error"

def to_roman(num):
    if num <= 0:
        return "N/A"
    val = [1000,900,500,400,100,90,50,40,10,9,5,4,1]
    syms = ["M","CM","D","CD","C","XC","L","XL","X","IX","V","IV","I"]
    roman_num = ""
    i = 0
    while num > 0:
        for _ in range(num // val[i]):
            roman_num += syms[i]
            num -= val[i]
        i += 1
    return roman_num

def scientific_action(key):
    try:
        val = float(eval(st.session_state.expression)) if st.session_state.expression else 0
        if key == "sin": return str(math.sin(math.radians(val)))
        elif key == "cos": return str(math.cos(math.radians(val)))
        elif key == "tan": return str(math.tan(math.radians(val)))
        elif key == "log": return str(math.log10(val))
        elif key == "ln": return str(math.log(val))
        elif key == "x²": return str(val**2)
        elif key == "√": return str(math.sqrt(val))
        elif key == "x³": return str(val**3)
        elif key == "xʸ": return "**"
        elif key == "1/x": return str(1/val)
        elif key == "x!": return str(math.factorial(int(val)))
        elif key == "π": return str(math.pi)
        elif key == "e": return str(math.e)
        else: return str(val)
    except:
        return "Error"

def memory_action(key):
    try:
        val = float(eval(st.session_state.expression)) if st.session_state.expression else 0
        if key == "mc": st.session_state.memory = 0
        elif key == "m+": st.session_state.memory += val
        elif key == "m-": st.session_state.memory -= val
        elif key == "mr": st.session_state.expression = str(st.session_state.memory)
    except:
        st.session_state.expression = "Error"

# --- Layout ---
st.title("iPhone Style Calculator")

# Display
st.text_input("Expression", value=st.session_state.expression, key="display", disabled=True)

# Mode Toggle
mode_col1, mode_col2 = st.columns([1,1])
with mode_col1:
    if st.button("Standard"):
        st.session_state.mode = "Standard"
with mode_col2:
    if st.button("Scientific"):
        st.session_state.mode = "Scientific"

# Standard Buttons
buttons_standard = [
    ["AC", "+/-", "%", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "−"],
    ["1", "2", "3", "+"],
    ["0", ".", "="]
]

# Scientific Buttons
buttons_scientific = [
    ["(", ")", "mc", "m+", "m-", "mr"],
    ["2ⁿᵈ", "x²", "x³", "xʸ", "ln", "log"],
    ["1/x", "√", "x!", "sin", "cos", "tan"],
    ["π", "e", "Deg", "Rand", "sinh", "cosh"]
]

# --- Button Handlers ---
def handle_button(btn):
    if btn == "AC":
        st.session_state.expression = ""
    elif btn == "=":
        st.session_state.expression = calculate(st.session_state.expression)
    elif btn == "+/-":
        if st.session_state.expression:
            if st.session_state.expression[0] == "-":
                st.session_state.expression = st.session_state.expression[1:]
            else:
                st.session_state.expression = "-" + st.session_state.expression
    elif btn in ["mc","m+","m-","mr"]:
        memory_action(btn)
    elif btn == "ROMAWI":
        try:
            st.session_state.expression = to_roman(int(eval(st.session_state.expression)))
        except:
            st.session_state.expression = "Error"
    elif st.session_state.mode=="Scientific" and btn in ["sin","cos","tan","log","ln","√","x²","x³","xʸ","1/x","x!","π","e"]:
        res = scientific_action(btn)
        if btn in ["xʸ","π","e"]:
            st.session_state.expression += res
        else:
            st.session_state.expression = res
    else:
        st.session_state.expression += fix_symbol(btn)

# --- Render Standard Buttons ---
st.write("### Standard Buttons")
for row in buttons_standard:
    cols = st.columns(len(row))
    for i, btn in enumerate(row):
        if cols[i].button(btn):
            handle_button(btn)

# --- Render Scientific Buttons if mode ---
if st.session_state.mode == "Scientific":
    st.write("### Scientific Buttons")
    for row in buttons_scientific:
        cols = st.columns(len(row))
        for i, btn in enumerate(row):
            if cols[i].button(btn):
                handle_button(btn)

# --- ROMAWI Button ---
if st.button("ROMAWI"):
    handle_button("ROMAWI")

