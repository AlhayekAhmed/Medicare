"""واجهة Streamlit الأولية لنظام Medi-CARE.

تتصل هذه الواجهة حصراً بواجهة FastAPI ولا تصل إلى قاعدة البيانات مباشرة.
"""

import os
from datetime import date

import requests
import streamlit as st

API_URL = os.getenv("MEDICARE_API_URL", "http://127.0.0.1:8000").rstrip("/")

st.set_page_config(page_title="Medi-CARE", page_icon="⚕", layout="wide")
st.title("Medi-CARE")
st.caption("نظام إدارة موثوقية وهندسة الأصول السريرية")


def api_error_message(response: requests.Response) -> str:
    """يستخرج رسالة مفهومة من استجابة API غير الناجحة."""
    try:
        detail = response.json().get("detail")
        if detail:
            return str(detail)
    except ValueError:
        pass
    return response.text or "تعذر إتمام الطلب."


def fetch_devices() -> list[dict]:
    """يجلب الأجهزة من واجهة API فقط."""
    response = requests.get(f"{API_URL}/devices/", timeout=10)
    response.raise_for_status()
    return response.json()


def add_device(payload: dict) -> requests.Response:
    """يرسل جهازاً جديداً إلى واجهة API فقط."""
    return requests.post(f"{API_URL}/devices/", json=payload, timeout=10)


page = st.sidebar.radio("القائمة", ["عرض الأجهزة", "إضافة جهاز"])
st.sidebar.divider()
st.sidebar.caption(f"عنوان API: {API_URL}")

if page == "عرض الأجهزة":
    st.subheader("سجل الأجهزة الطبية")
    try:
        devices = fetch_devices()
    except requests.RequestException as exc:
        st.error(f"تعذر الاتصال بواجهة API: {exc}")
    else:
        if not devices:
            st.info("لا توجد أجهزة مسجلة حتى الآن.")
        else:
            st.dataframe(devices, use_container_width=True, hide_index=True)

else:
    st.subheader("إضافة جهاز طبي")
    st.caption("جميع الحقول أدناه مطلوبة لحفظ سجل الجهاز.")

    with st.form("device_form", clear_on_submit=True):
        left_column, right_column = st.columns(2)

        with left_column:
            name = st.text_input("اسم الجهاز")
            model = st.text_input("الموديل")
            serial_number = st.text_input("الرقم التسلسلي")
            manufacturer = st.text_input("الشركة المصنعة")

        with right_column:
            supplier = st.text_input("المورد")
            location = st.text_input("الموقع")
            purchase_date = st.date_input("تاريخ الشراء", value=date.today())
            warranty_end = st.date_input("نهاية الضمان", value=date.today())

        submitted = st.form_submit_button("حفظ الجهاز", type="primary")

    if submitted:
        payload = {
            "name": name.strip(),
            "model": model.strip(),
            "serial_number": serial_number.strip(),
            "manufacturer": manufacturer.strip(),
            "supplier": supplier.strip(),
            "location": location.strip(),
            "purchase_date": purchase_date.isoformat(),
            "warranty_end": warranty_end.isoformat(),
        }

        if not all(
            payload[key]
            for key in (
                "name",
                "model",
                "serial_number",
                "manufacturer",
                "supplier",
                "location",
            )
        ):
            st.warning("يرجى تعبئة جميع الحقول النصية قبل الحفظ.")
        else:
            try:
                response = add_device(payload)
            except requests.RequestException as exc:
                st.error(f"تعذر الاتصال بواجهة API: {exc}")
            else:
                if response.status_code == 201:
                    st.success("تمت إضافة الجهاز بنجاح.")
                else:
                    st.error(api_error_message(response))
