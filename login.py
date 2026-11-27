import streamlit as st
import mysql.connector
import menu

# Mengecek status login
if "login" not in st.session_state:
    st.session_state["login"] = False

# =====================
# HALAMAN LOGIN
# =====================
if not st.session_state["login"]:

    st.title("☕ Aplikasi Kafe")

    pilihan = st.radio(
        "Pilih Aktivitas",
        ["Login", "Register"],
        horizontal=True
    )

    # LOGIN
    if pilihan == "Login":

        st.subheader("Login Pengguna")

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Masuk"):

            db = mysql.connector.connect(
                host="localhost",
                port=3306,
                user="root",
                password="",
                database="db_cafe"
            )

            cursor = db.cursor()

            sql = "SELECT * FROM users WHERE username=%s AND password=%s"
            cursor.execute(sql, (username, password))

            hasil = cursor.fetchone()

            if hasil:
                st.session_state["login"] = True
                st.session_state["username"] = username
                st.rerun()
            else:
                st.error("Login Gagal!")

            cursor.close()
            db.close()

# REGISTER
    elif pilihan == "Register":

        st.subheader("Pendaftaran Pengguna Baru")

        nama = st.text_input("Nama")
        username = st.text_input("Username Baru")
        password = st.text_input("Password Baru", type="password")
        nomor_telepon = st.text_input("Nomor Telepon")

        if st.button("Daftar"):
            nama = nama.strip()
            username = username.strip()
            nomor_telepon = nomor_telepon.strip() or None

            if not nama or not username or not password.strip():
                st.error("Nama, username, dan password tidak boleh kosong.")
            else:
                db = mysql.connector.connect(
                    host="localhost",
                    port=3306,
                    user="root",
                    password="",
                    database="db_cafe"
                )

                cursor = db.cursor()

                cursor.execute(
                    "SHOW COLUMNS FROM users LIKE %s",
                    ("nomor_telepon",)
                )
                if cursor.fetchone() is None:
                    cursor.execute(
                        "ALTER TABLE users "
                        "ADD COLUMN nomor_telepon VARCHAR(20) NULL"
                    )

                cursor.execute(
                    "SELECT 1 FROM users WHERE username = %s",
                    (username,)
                )

                if cursor.fetchone():
                    st.error("Username sudah digunakan.")
                else:
                    sql = """
                        INSERT INTO users (nama, username, password, nomor_telepon)
                        VALUES (%s, %s, %s, %s)
                        """

                    cursor.execute(
                        sql,
                        (nama, username, password, nomor_telepon)
                    )
                    db.commit()
                    st.success("Register Berhasil!")

                cursor.close()
                db.close()

# =====================
# HALAMAN MENU
# =====================
else:
    menu.tampilkan_menu()