import streamlit as st
from pathlib import Path
import os

st.set_page_config(page_title="CRUD File Manager", layout="centered")

st.title("📁 CRUD File Manager")

# ---------------- CREATE FILE ----------------

def create_file(file_name, content):
    p = Path(file_name)

    if p.exists():
        st.error("FILE ALREADY EXISTS")
    else:
        with open(file_name, 'w') as file:
            file.write(content)

        st.success("FILE CREATED SUCCESSFULLY")


# ---------------- READ FILE ----------------

def read_file(file_name):
    p = Path(file_name)

    if p.exists():
        with open(file_name, 'r') as file:
            data = file.read()

        st.text_area("File Content", data, height=200)

    else:
        st.error("FILE NOT FOUND")


# ---------------- UPDATE FILE ----------------

def update_file(file_name, content, mode):
    p = Path(file_name)

    if p.exists():

        if mode == "Overwrite":
            with open(file_name, 'w') as file:
                file.write(content)

        elif mode == "Append":
            with open(file_name, 'a') as file:
                file.write(content)

        st.success("FILE UPDATED")

    else:
        st.error("FILE NOT FOUND")


# ---------------- DELETE FILE ----------------

def delete_file(file_name):
    p = Path(file_name)

    if p.exists():
        os.remove(p)
        st.success("FILE DELETED")

    else:
        st.error("FILE NOT FOUND")


# ---------------- RENAME FILE ----------------

def rename_file(old_name, new_name):
    p = Path(old_name)

    if p.exists():
        p.rename(new_name)
        st.success("FILE RENAMED")

    else:
        st.error("FILE NOT FOUND")


# ---------------- CREATE FOLDER ----------------

def create_folder(folder_name):
    p = Path(folder_name)

    if p.exists():
        st.error("FOLDER ALREADY EXISTS")

    else:
        p.mkdir()
        st.success("FOLDER CREATED")


# ---------------- DELETE FOLDER ----------------

def delete_folder(folder_name):
    p = Path(folder_name)

    if p.exists():
        p.rmdir()
        st.success("FOLDER DELETED")

    else:
        st.error("FOLDER NOT FOUND")


# ---------------- SIDEBAR ----------------

option = st.sidebar.selectbox(
    "Choose Operation",
    [
        "Create File",
        "Read File",
        "Update File",
        "Delete File",
        "Rename File",
        "Create Folder",
        "Delete Folder"
    ]
)

# ---------------- UI ----------------

if option == "Create File":

    st.subheader("Create File")

    file_name = st.text_input("Enter File Name")
    content = st.text_area("Enter Content")

    if st.button("Create"):
        create_file(file_name, content)

# ------------------------------------------------

elif option == "Read File":

    st.subheader("Read File")

    file_name = st.text_input("Enter File Name")

    if st.button("Read"):
        read_file(file_name)

# ------------------------------------------------

elif option == "Update File":

    st.subheader("Update File")

    file_name = st.text_input("Enter File Name")

    mode = st.radio(
        "Select Update Type",
        ["Overwrite", "Append"]
    )

    content = st.text_area("Enter New Content")

    if st.button("Update"):
        update_file(file_name, content, mode)

# ------------------------------------------------

elif option == "Delete File":

    st.subheader("Delete File")

    file_name = st.text_input("Enter File Name")

    if st.button("Delete"):
        delete_file(file_name)

# ------------------------------------------------

elif option == "Rename File":

    st.subheader("Rename File")

    old_name = st.text_input("Old File Name")
    new_name = st.text_input("New File Name")

    if st.button("Rename"):
        rename_file(old_name, new_name)

# ------------------------------------------------

elif option == "Create Folder":

    st.subheader("Create Folder")

    folder_name = st.text_input("Folder Name")

    if st.button("Create Folder"):
        create_folder(folder_name)

# ------------------------------------------------

elif option == "Delete Folder":

    st.subheader("Delete Folder")

    folder_name = st.text_input("Folder Name")

    if st.button("Delete Folder"):
        delete_folder(folder_name)   
        