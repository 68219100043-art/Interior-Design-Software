#สามารถเปลี่ยนชื่อไฟล์ได้ ตรงคำว่า testapp แต่ละต้องตรงกับด้านล่าง
import streamlit as st

#ตั้งค่าเว็บไซต์
st.set_page_config(
    page_title="HOME DESIGN STUDIO",
    page_icon="🏠"
)

#กำหนดราคาตั๋ว
prices = {
   "Minimal":1500,
    "Modern":3000,
    "Luxury":5000
}

#แสดงหัวข้อเว็บไซต์
st.title("🏠BOOKING MUSIC FESTIVAL")
st.write("โปรแกรมออกแบบและประเมินราคาการตกแต่งบ้าน")

st.divider()

#แสดงประเภทตั๋ว
st.subheader("สไตล์การตกแต่งบ้าน")
col1, col2, col3 = st.columns(3)
with col1:
  st.info("Minimal")
  st.write("1500 บาท")

with col2:
  st.info("Modern")
  st.write("3000 บาท")

with col3:
  st.info("Luxury")
  st.write("5000 บาท")

st.divider()

#แบบฟอร์มสั่งซื้อ
st.subheader("แบบฟอร์มประเมินราคาตกแต่ง")
name = st.text_input("ชื่อลูกค้า")
ticket = st.selectbox(
    "เลือกสไตล์การตกแต่ง",
    ["Minimal","Modern","Luxury"]
)
quantity = st.number_input(
    "จำนวนห้อง",
    min_value =1,
    max_value =10,
    value =1
)

#คำนวณราคาตั๋ว
price = prices[ticket]
total = price * quantity

st.write("ราคาต่อห้อง: ",price,"บาท")
st.write("จำนวน: ",quantity,"ห้อง")
st.subheader(f"ยอดรวม{total:,}บาท")
st.divider()
#การยืนยันคำสั่งซื้อ
if st.button("ยืนยันการจองออกแบบ"):
  if name == " ":
    st.error("กรุณากรอกชื่อลูกค้า")
  else:
    st.success("บันทึกข้อมูลการออกแบบเรียบร้อยแล้ว!")

    st.subheader("สรุปรายการออกแบบบ้าน")

    st.write("ชื่อลูกค้า:",name)
    st.write("สไตล์การตกแต่ง:",ticket)
    st.write("จำนวน:",quantity,"ห้อง")
    st.write("ราคาต่อห้อง:",price,"บาท")

    st.success(f"ยอดชำระ{total:,}บาท")
st.caption("HOME DESIGN STUDIO")
