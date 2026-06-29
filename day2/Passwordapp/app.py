import streamlit as st
st.title("Password Analyser");
password=st.text_input("Enter the Password",type="password")
#st.button("validate")
if st.button("validate"):
    upper=lower=digit=special=False
    for ch in password:
        if ch.isupper():
            upper=True
        elif ch.islower():
            lower=True
        elif ch.isdigit():
            digit=True
        else:
            special=True
    if len(password)>=8 and upper and lower and digit and special:
        st.success("Strong Password.. Thank you")
    else:
        st.error("Invalid Password")
        if len(password)<8:
            st.write("password must contain at least 8 Chaarcters")
        if not upper:
            st.write("Must Contain A Uppercase")
        if not lower:
            st.write("Must Contain A Lowercase")
        if not digit:
            st.write("Must Contain A Digit")
        if not special:
            st.write("Must Contain A Special")