import streamlit as st

def show_chat_history():

    for msg in st.session_state.messages:

        avatar = "🤖" if msg["role"] == "assistant" else "🤵"
        with st.chat_message(msg["role"], avatar=avatar):
            # Tampilkan nama jika tersedia, diikuti dengan konten pesan
            if "name" in msg and msg["name"]:
                st.markdown(f"**{msg['name']}**: {msg['content']}")
            else:
                st.markdown(msg["content"])

def add_message(role, content, name=None):

    message_data = {"role": role, "content": content}
    if name:
        message_data["name"] = name
    st.session_state.messages.append(message_data)