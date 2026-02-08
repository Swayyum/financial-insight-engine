import streamlit as st
import requests
import json

# Configuration
API_URL = "http://rag-api:8000"  # Changes for Docker networking

st.set_page_config(page_title="Financial Insight Engine", layout="wide")

st.title("💰 Financial Insight Engine")
st.markdown("Analyze your financial documents with AI-powered precision.")

# Sidebar for File Upload
with st.sidebar:
    st.header("📄 Document Upload")
    uploaded_file = st.file_uploader("Upload a PDF Report", type=["pdf"])
    
    if uploaded_file is not None:
        if st.button("Analyze Document"):
            with st.spinner("Processing..."):
                files = {"file": (uploaded_file.name, uploaded_file, uploaded_file.type)}
                try:
                    import time
                    start_time = time.time()
                    response = requests.post(f"{API_URL}/upload", files=files)
                    end_time = time.time()
                    if response.status_code == 200:
                        st.success(f"Successfully processed {uploaded_file.name} in {end_time - start_time:.2f} seconds!")
                        st.json(response.json())
                    else:
                        st.error(f"Error: {response.text}")
                except Exception as e:
                    st.error(f"Connection Error: {e}")

# Main Chat Interface
st.header("💬 Chat with your Data")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat Input
if prompt := st.chat_input("Ask a question about the report..."):
    # Add user message to state
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Get Bot Response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                import time
                start_time = time.time()
                response = requests.post(f"{API_URL}/query", json={"query": prompt})
                end_time = time.time()
                if response.status_code == 200:
                    data = response.json()
                    answer = data.get("answer", "No answer found.")
                    citations = data.get("context", [])
                    
                    st.markdown(answer)
                    st.caption(f"⏱️ Response generated in {end_time - start_time:.2f} seconds")
                    
                    if citations:
                        st.markdown("---")
                        st.caption("🔍 **Sources:**")
                        for citation in citations:
                            st.caption(f"- {citation}")
                    
                    st.session_state.messages.append({"role": "assistant", "content": answer})
                else:
                    st.error(f"Error: {response.text}")
            except Exception as e:
                st.error(f"Connection Error: {e}")
