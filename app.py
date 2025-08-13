import streamlit as st
import time
import tempfile
import os
from audio_recorder_streamlit import audio_recorder
from datetime import datetime

# セッション状態の初期化
if "recording" not in st.session_state:
    st.session_state.recording = False
if "start_time" not in st.session_state:
    st.session_state.start_time = None
if "audio_file" not in st.session_state:
    st.session_state.audio_file = None

def start_recording():
    st.session_state.recording = True
    st.session_state.start_time = time.time()
    st.session_state.audio_file = None

def stop_recording():
    st.session_state.recording = False
    st.session_state.start_time = None

def save_audio(audio_bytes):
    if not audio_bytes:
        return None
    # 一時ファイルの保存先を明示的に指定
    temp_dir = tempfile.gettempdir()
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    temp_file_path = os.path.join(temp_dir, f"recorded_audio_{timestamp}.wav")
    with open(temp_file_path, "wb") as temp_file:
        temp_file.write(audio_bytes)
    return temp_file_path

st.title("🎙️ シンプル録音アプリ")

# 録音ボタン
if st.session_state.recording:
    btn_label = "⏹️ 録音停止"
    btn_type = "secondary"
else:
    btn_label = "🎙️ 録音開始"
    btn_type = "primary"

if st.button(btn_label, type=btn_type):
    if st.session_state.recording:
        stop_recording()
    else:
        start_recording()

# 録音状態の表示
if st.session_state.recording:
    st.info("🎙️ 録音中...")
    if st.session_state.start_time:
        elapsed = time.time() - st.session_state.start_time
        st.write(f"経過時間: {int(elapsed)}秒")
    
    # 録音機能
    audio_bytes = audio_recorder()
    if audio_bytes:
        audio_file = save_audio(audio_bytes)
        if audio_file:
            st.session_state.audio_file = audio_file
            st.success(f"音声ファイルを保存しました: {audio_file}")
            stop_recording()

# 保存された音声ファイルの表示
if st.session_state.audio_file:
    st.audio(st.session_state.audio_file)
    if st.download_button(
        label="📥 音声ファイルをダウンロード",
        data=open(st.session_state.audio_file, "rb").read(),
        file_name=os.path.basename(st.session_state.audio_file),
        mime="audio/wav"
    ):
        st.success("ダウンロードが完了しました") 