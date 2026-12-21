
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# 1. Cấu hình trang
st.set_page_config(
    page_title="Quản lý điểm sinh viên",
    page_icon="🎓",
    layout="wide"
)

# 2. Tiêu đề ứng dụng
st.title("🎓 QUẢN LÝ ĐIỂM SINH VIÊN")
st.write("Ứng dụng quản lý và thống kê điểm học tập của sinh viên.")

# 3. Tạo dữ liệu sinh viên
data = {
        "Họ và Tên": ["Lê Diễm Thùy", "Phạm bảo An", "Nguyễn Cẩm Chi", "Nguyễn Anh Dũng", "Hồ Nhật Hà", "Hoàng Lan Anh", "Phạm Nhật Minh", "Hoàng Bảo Nam", "Ngô Trọng Phúc", "Trần Quỳnh Trang"],
    "Điểm chuyên cần": [8, 9, 5, 9, 8, 7, 9, 7, 8, 9.5],
    "Điểm giữa kì":    [7.5, 8, 6.5, 9, 7, 6, 8.5, 7, 7.5, 9],
    "Điểm cuối kì":    [7.8, 8, 6, 9.5, 7, 5.6, 8.6, 6, 5, 9.5],
}

df = pd.DataFrame(data)

# 4. Tính điểm tổng kết
df["Tong_ket"]=(0.2*df["Điểm chuyên cần"]+ 0.3*df["Điểm giữa kì"]+ 0.5*df["Điểm cuối kì"]).round(2)

# 5. Xếp loại sinh viên
def xep_loai(diem):
    if diem >= 8.5:
        return 'Giỏi'
    elif diem >= 7:
        return 'Khá'
    elif diem >= 5:
        return 'Trung bình'
    else:
        return 'Yếu'

df['Xep_loai'] = df['Tong_ket'].apply(xep_loai)

# 6. Hiển thị bảng điểm
st.header("1. Bảng điểm sinh viên")

bang_diem = df.rename(columns={
    'Họ và Tên': 'Họ tên',
    'Điểm chuyên cần': 'Chuyên cần',
    'Điểm giữa kì': 'Giữa kỳ',
    'Điểm cuối kì': 'Cuối kỳ',
    'Tong_ket': 'Tổng kết',
    'Xep_loai': 'Xếp loại'
})

st.dataframe(bang_diem, use_container_width=True)

# 7. Thống kê
st.header("2. Thống kê kết quả học tập")

diem_tb = df['Tong_ket'].mean()
sv_max = df.loc[df['Tong_ket'].idxmax()]
sv_min = df.loc[df['Tong_ket'].idxmin()]
so_sv_dat = (df['Tong_ket'] >= 5).sum()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Điểm trung bình", round(diem_tb, 2))
col2.metric("Điểm cao nhất", sv_max['Tong_ket'])
col3.metric("Điểm thấp nhất", sv_min['Tong_ket'])
col4.metric("Số sinh viên đạt", so_sv_dat)

st.write("🏆 Sinh viên cao điểm nhất:", sv_max['Họ và Tên'])
st.write("📌 Sinh viên thấp điểm nhất:", sv_min['Họ và Tên'])

# 8. Chọn sinh viên
st.header("3. Tra cứu thông tin sinh viên")

ten_sv = st.selectbox(
    "Chọn sinh viên:",
    df['Họ và Tên']
)

sv = df[df['Họ và Tên'] == ten_sv].iloc[0]

st.subheader("Thông tin sinh viên: " + ten_sv)

col1, col2, col3 = st.columns(3)

col1.metric("Chuyên cần", sv['Điểm chuyên cần'])
col2.metric("Giữa kỳ", sv['Điểm giữa kì'])
col3.metric("Cuối kỳ", sv['Điểm cuối kì'])

st.metric("Điểm tổng kết", sv['Tong_ket'])
st.success("Xếp loại: " + sv['Xep_loai'])

# 9. Biểu đồ điểm tổng kết
st.header("4. Biểu đồ điểm tổng kết")

fig, ax = plt.subplots(figsize=(10, 5))

ax.bar(
    df['Họ và Tên'],
    df['Tong_ket'],
    color='skyblue'
)

ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Họ tên sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
ax.grid(axis='y', linestyle='--', alpha=0.5)

st.pyplot(fig)

# 10. Thông tin người tạo ứng dụng
st.markdown("---")
st.caption("Người thực hiện: [Lê Diễm Thùy]")
st.caption("MSSV: [042308002563]")
