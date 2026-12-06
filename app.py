
import streamlit as st
import pandas as pd
import random
from datetime import datetime
from zoneinfo import ZoneInfo

# ページ設定
st.set_page_config(
    page_title="中学受験　塾 by むさ",
    page_icon="📚",
    layout="centered"
)

# 日本の日付
today = datetime.now(
    ZoneInfo("Asia/Tokyo")
).date()

# 問題データ読み込み
@st.cache_data
def load_questions():
    return pd.read_csv(
    "question.csv",
    dtype={"answer": str},
    encoding="cp932"
)
df = load_questions()

# 今日の問題を決定
def get_daily_question():
    questions = df.to_dict("records")

    rng = random.Random(today.isoformat())

    return rng.choice(questions)

# タイトル
st.title("📚 中学受験　塾 by むさ")

st.caption(
    f"今日の日付：{today.strftime('%Y年%m月%d日')}"
)

st.divider()

# トップ画面
st.subheader("今日の問題に挑戦！")

st.write(
    "毎日1問、中学入試レベルの算数に挑戦しましょう。"
)

if st.button("🎯 今日の問題", use_container_width=True):

    st.session_state["started"] = True
    st.session_state["show_answer"] = False

# 問題表示
if st.session_state.get("started", False):

    q = get_daily_question()

    st.divider()

    st.subheader("今日の問題")

    col1, col2 = st.columns(2)

    col1.metric("分野", q["category"])
    col2.metric("難易度", f"偏差値目安 {q['difficulty']}")

    st.write(f"### {q['sub_category']}")

    st.write(q["question"])

    st.divider()

    st.subheader("答えを入力してください")

    answer = st.text_input(
        "答え（数字で入力）",
        key="user_answer"
    )

    if st.button("答え合わせ", use_container_width=True):

        if answer.strip() == "":
            st.warning("答えを入力してください。")

        else:
            st.session_state["show_answer"] = True

    # 解答・解説
    if st.session_state.get("show_answer", False):

        correct = str(q["answer"]).strip()
        user = st.session_state.get(
            "user_answer", ""
        ).strip().replace(",", "")

        st.divider()

        if user == correct:
            st.success("🎉 正解です！")
        else:
            st.error("残念！もう一度解説を確認しましょう。")

        st.subheader(f"正解：{correct}")

        st.write("### 解説")

        st.write(q["explanation"])

st.divider()

st.caption(
    "中学受験　塾 by むさ｜毎日1問チャレンジ"
)
