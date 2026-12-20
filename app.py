#8. TAO WEB APP BANG STREAMLIT
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
# Cau hinh trang
st.set_page_config(
    page_title="Quan ly diem sinh vien",
    page_icon="📚",
    layout="wide")
# Tieu de
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")
# Tao du lieu
data = {"Ho_ten": ["Nguyen Van An", "Tran Thi Binh",
        "Le Minh Chi", "Pham Quoc Dung",
        "Hoang Thi Ha", "Nguyen Van Lan",
        "Tran Minh Khanh", "Le Hoang Nam",
        "Pham Minh Phuc", "Vo Thi Trang"],
    "Chuyen_can": [9, 8, 7, 10, 8, 7, 9, 8, 8, 10],
    "Giua_ky": [8, 7, 8, 9, 7, 6, 9, 8, 7, 9],
    "Cuoi_ky": [9, 8, 7, 9, 8, 7, 10, 8, 8, 9]}
df = pd.DataFrame(data)
# Tinh diem tong ket
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"]
    + 0.3 * df["Giua_ky"]
    + 0.5 * df["Cuoi_ky"]).round(2)
# Xep loai
def xep_loai(diem):
    if diem >= 8.5:
        return "Gioi"
    elif diem >= 7:
        return "Kha"
    elif diem >= 5:
        return "Trung binh"
    else:
        return "Yeu"
df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)
# Hien thi bang diem
st.subheader("1. Bang diem sinh vien")
bang_diem = df.rename(columns={"Ho_ten": "Ho ten",
    "Chuyen_can": "Chuyen can",
    "Giua_ky": "Giua ky",
    "Cuoi_ky": "Cuoi ky",
    "Tong_ket": "Tong ket",
    "Xep_loai": "Xep loai"})
st.dataframe(bang_diem, use_container_width=True)
# Thong ke
st.subheader("2. Thong ke ket qua hoc tap")
diem_tb = df["Tong_ket"].mean()
sv_cao = df.loc[df["Tong_ket"].idxmax()]
sv_thap = df.loc[df["Tong_ket"].idxmin()]
so_sv_dat = (df["Tong_ket"] >= 5).sum()
col1, col2, col3, col4 = st.columns(4)
col1.metric("Diem trung binh", round(diem_tb, 2))
col2.metric("So sinh vien dat", so_sv_dat)
col3.metric("Diem cao nhat", sv_cao["Tong_ket"])
col4.metric("Diem thap nhat", sv_thap["Tong_ket"])
st.write("Sinh vien cao nhat:",
         sv_cao["Ho_ten"], "-", sv_cao["Tong_ket"])
st.write("Sinh vien thap nhat:",
         sv_thap["Ho_ten"], "-", sv_thap["Tong_ket"])
# Chon sinh vien
st.subheader("3. Tra cuu diem sinh vien")
ten_sv = st.selectbox(
    "Chon sinh vien:",
    df["Ho_ten"])
sv = df[df["Ho_ten"] == ten_sv].iloc[0]
st.write("Ho ten:", sv["Ho_ten"])
st.write("Diem chuyen can:", sv["Chuyen_can"])
st.write("Diem giua ky:", sv["Giua_ky"])
st.write("Diem cuoi ky:", sv["Cuoi_ky"])
st.write("Diem tong ket:", sv["Tong_ket"])
st.write("Xep loai:", sv["Xep_loai"])
# Bieu do
st.subheader("4. Bieu do diem tong ket")
fig, ax = plt.subplots(figsize=(10, 5))
ax.barh(df["Ho_ten"], df["Tong_ket"])
ax.set_xlabel("Diem tong ket")
ax.set_ylabel("Ho ten sinh vien")
ax.set_title("Bieu do diem tong ket cua 10 sinh vien")
ax.set_xlim(0, 10)
st.pyplot(fig)
# Thong tin nguoi tao
st.markdown("---")
st.caption("Nguoi tao ung dung: [Le Nguyen Truc Nhi]")
st.caption("MSSV: [082308001813]")
