import streamlit as st
import pandas as pd

# ページ設定：スマホで見た時にちょうど良い幅にする
st.set_page_config(page_title="本のリサーチリスト", layout="centered")

st.title("📚 本のリサーチリスト")
st.write("巻・ページを入力すると、自動で並び替えて一覧にします。")

# --- データの保持設定 ---
if "memo_data" not in st.session_state:
    st.session_state.memo_data = []

# --- 入力エリア ---
with st.form("input_form", clear_on_submit=True):
    # スマホだと縦に並びがちなので、2列に分けてコンパクトに
    c1, c2 = st.columns(2)
    with c1:
        vol = st.number_input("巻", min_value=1, step=1, value=1)
    with c2:
        page = st.number_input("ページ", min_value=1, step=1, value=1)
    
    text = st.text_input("引用・メモの一文")
    
    submit = st.form_submit_button("リストに追加 ＋")

# --- データの追加処理 ---
if submit:
    if text:
        new_entry = {"巻": vol, "ページ": page, "内容": text}
        st.session_state.memo_data.append(new_entry)
        st.toast(f"{vol}巻 {page}P を追加しました！") # 画面端にふわっと通知
    else:
        st.warning("内容を入力してください")

# --- 表示エリア ---
if st.session_state.memo_data:
    st.divider()
    
    # データを表（DataFrame）に変換
    df = pd.DataFrame(st.session_state.memo_data)
    
    # 【重要】巻とページで並び替え
    df = df.sort_values(by=["巻", "ページ"])
    
    # 表の表示（1ページに10~20段ほど表示されるイメージ）
    # スマホで見やすいようにインデックス（行番号）は隠します
    st.dataframe(
        df, 
        use_container_width=True, 
        hide_index=True
    )

    st.write(f"現在の登録数: {len(df)} 件 / 目標 3000件")
    
    # リセット機能
    if st.button("全データを消去"):
        st.session_state.memo_data = []
        st.rerun()
else:
    st.info("データがありません。上のフォームから入力してね！")

