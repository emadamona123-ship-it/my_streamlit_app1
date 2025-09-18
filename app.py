import streamlit as st
import pandas as pd
import pickle

try:
    with open('regression_model.pkl', 'rb') as file:
        cost_model = pickle.load(file)
    with open('time_regression_model.pkl', 'rb') as file:
        time_model = pickle.load(file)
except FileNotFoundError:
    st.error("خطأ: لم يتم العثور على أحد ملفات النماذج. تأكد من وجودها في نفس مجلد التطبيق.")
    st.stop()

st.title('تطبيق تخمين تكلفة وزمن المشروع')
st.header('أدخل خصائص المشروع')

area = st.number_input('المساحة (بالمتر المربع)', min_value=1.0, value=500.0)
floors = st.number_input('عدد الطوابق', min_value=1, value=2)

quality_options = {
    'low': 0,
    'middle': 1,
    'high': 2
}
quality = st.selectbox('جودة المشروع', list(quality_options.keys()))

if st.button('توقع التكلفة والزمن'):
    quality_numeric = quality_options[quality]

    input_data = pd.DataFrame([[area, floors, quality_numeric]],
                              columns=['area', 'floors', 'quality'])

    predicted_cost = cost_model.predict(input_data)[0]
    predicted_time = time_model.predict(input_data)[0]

    st.subheader('النتائج المتوقعة:')
    st.write(f"التكلفة المتوقعة: {predicted_cost:.2f}")
    st.write(f"الزمن المتوقع: {predicted_time:.2f}")