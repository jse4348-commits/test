import streamlit as st
import pandas as pd
from common import summarize

st.set_page_config(page_title="매출 관리 프로그램", layout="wide")
st.title("매출 관리 프로그램")
st.markdown("매출 데이터를 관리합니다.")

st.sidebar.header("데이터 관리")

if "pos_orders" not in st.session_state:
    st.session_state.pos_orders = []

if "messages" not in st.session_state:
    st.session_state.messages = []

if "result" not in st.session_state:
    st.session_state.result = None

if st.sidebar.button("데이터 초기화"):
    st.session_state.pos_orders = []
    st.session_state.messages = []
    st.session_state.result = None

base_rows = [
    {"product": "콘칩", "quantity": 10, "price": 3000},
    {"product": "빼빼로", "quantity": 5, "price": 1500},
    {"product": "포카칩", "quantity": 8, "price": 1500},
    {"product": "쫀득쿠키칩", "quantity": 9, "price": 2000},
]

all_rows = st.session_state.pos_orders + base_rows

@st.cache_data(ttl=60)
def cached_summary(rows):
    return summarize(rows)

if st.sidebar.button("요약 캐시 초기화"):
    cached_summary.clear()

with st.spinner("집계 중..."):
    st.session_state.result = cached_summary(all_rows)

tab1, tab2, tab3 = st.tabs(["매출 대시보드", "POS 주문", "매출 도우미"])

with tab1:
    options = ["전체"] + sorted({row["product"] for row in all_rows})
    selected = st.selectbox("상품 선택", options)

    if selected == "전체":
        filtered_rows = all_rows
    else:
        filtered_rows = [row for row in all_rows if row["product"] == selected]

    result = summarize(filtered_rows)

    col, col2, col3 = st.columns(3)

    col.metric("총 매출", f"{result['revenue']:,}원")
    col2.metric("판매 수량", result['quantity'])
    col3.metric("거래건수", len(result['by_product']))

    if filtered_rows:
        df = pd.DataFrame(filtered_rows)

        df["subtotal"] = df["quantity"] * df["price"]

        st.dataframe(df, use_container_width=True, hide_index=True)

        st.bar_chart(data=df.groupby("product")["subtotal"].sum())
    else:
        st.info("선택한 상품에 대한 데이터가 없습니다.")

with tab2:
    with st.form("order", clear_on_submit=True):
        name = st.text_input("상품명")
        quantity = st.number_input("수량", min_value=1)
        price = st.number_input("단가", min_value=1)

        submit = st.form_submit_button("등록")

    if submit:
        if 1 <= len(name.strip()) <= 40:
            st.session_state.pos_orders.append({
                "product": name.strip(),
                "quantity": quantity,
                "price": price
            })
            st.session_state.result = quantity * price
            st.rerun()
        else:
            st.error("상품명을 확인하세요.")

    if st.session_state.result is not None:
        st.write("최근 주문 금액 : ", st.session_state.result)
    st.write(st.session_state.pos_orders)

with tab3:
    question = st.chat_input("질문을 입력하세요.")

    if question:
        if "총매출" in question:
            st.write(summarize["revenue"])

        elif "수량" in question:
            st.write(summarize["quantity"])

        elif "건수" in question:
            st.write(len(all_rows))
        else:
            st.write("총매출, 수량, 건수를 포함한 질문을 해주세요.")
