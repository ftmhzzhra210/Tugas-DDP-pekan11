import streamlit as st

st.title("Form Data Diri")
st.write("Silahkan isi data diri anda")
st.write("Made by Fatimah")

with st.form("form_Data_Diri"):
    nama = st.text_input("Nama")
    alamat = st.text_input("alamat")
    usia = st.text_input("Usia")
    submit = st.form_submit_button("submit")

if submit:
    st.success(f"Terima Kasih {nama} telah mengisi form data diri")
    st.write(f"Nama : {nama}")
    st.write(f"Alamat : {alamat}")
    st.write(f"Usia : {usia}")