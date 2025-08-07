import streamlit as st
import pandas as pd
import altair as alt
import numpy as np

st.set_page_config(page_title="국가별 MBTI 다양성 분석", layout="wide")

st.title("🌍 국가별 MBTI 다양성 지수 시각화")
st.markdown("""
이 앱은 각 국가의 MBTI 유형 분포를 기반으로 다양성 지수(샤논 엔트로피)를 계산하고 시각화합니다.
- 다양성 지수가 **높을수록** 다양한 MBTI 유형이 고르게 분포되어 있음을 의미합니다.
- 다양성 지수가 **낮을수록** 특정 MBTI 유형에 편중되어 있음을 의미합니다.
""")

# CSV 업로드
uploaded_file = st.file_uploader("/countriesMBTI_16types", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    mbti_cols = [col for col in df.columns if col != "Country"]

    # 다양성 지수(샤논 엔트로피) 계산 함수
    def shannon_entropy(row):
        probs = row.values
        probs = probs[probs > 0]  # 0을 제외
        return -np.sum(probs * np.log2(probs))

    # 국가별 다양성 지수 계산
    df["DiversityIndex"] = df[mbti_cols].apply(shannon_entropy, axis=1)

    # 상위/하위 국가 보기
    st.subheader("📊 다양성 지수 상위/하위 국가")
    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### 🏆 다양성 높은 국가 TOP 10")
        st.dataframe(df.sort_values("DiversityIndex", ascending=False)[["Country", "DiversityIndex"]].head(10), use_container_width=True)

    with col2:
        st.markdown("### 📉 다양성 낮은 국가 BOTTOM 10")
        st.dataframe(df.sort_values("DiversityIndex")[["Country", "DiversityIndex"]].head(10), use_container_width=True)

    # Altair 시각화
    st.subheader("📈 전체 국가 다양성 지수 시각화")
    chart_data = df[["Country", "DiversityIndex"]].sort_values("DiversityIndex", ascending=False)

    chart = alt.Chart(chart_data).mark_bar().encode(
        x=alt.X('DiversityIndex:Q', title='MBTI 다양성 지수 (샤논 엔트로피)'),
        y=alt.Y('Country:N', sort='-x', title='국가'),
        tooltip=['Country', 'DiversityIndex']
    ).properties(
        width=800,
        height=600,
        title='국가별 MBTI 다양성 지수'
    )

    st.altair_chart(chart, use_container_width=True)

else:
    st.info("먼저 CSV 파일을 업로드해주세요.")
