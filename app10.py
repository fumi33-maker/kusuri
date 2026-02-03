import streamlit as st
import datetime
import time

st.title("💊 お薬リマインダー")

# ユーザー設定
med_name = st.text_input("お薬の名前", "ビタミン剤")
target_time = st.time_input("通知する時間", datetime.time(9, 0))

st.write(f"現在の設定: {target_time} に {med_name} を飲む")

# 簡易的な待機ロジック（デプロイ環境では工夫が必要）
if st.button("リマインドを開始"):
    st.info("リマインダーが作動中です。ブラウザを閉じないでください。")
    while True:
        now = datetime.datetime.now().time()
        # 秒を切り捨てて比較
        if now.hour == target_time.hour and now.minute == target_time.minute:
            st.balloons() # お祝いの風船を飛ばす
            st.warning(f"⏰ 時間です！{med_name}を飲んでください！")
            break
        time.sleep(30) # 30秒ごとにチェック

        