import streamlit as st
from src.rag_pipeline import ask_question

st.set_page_config(
    page_title="Swiggy Annual Report RAG",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Swiggy Annual Report QA System")
st.write("Ask questions about the Swiggy Annual Report.")

if "messages" not in st.session_state:
    st.session_state.messages = []


query = st.text_input("Enter your question:")

if st.button("Ask"):

    if query:

        with st.spinner("Searching the report..."):

            answer, docs = ask_question(query)

       
        st.subheader("Answer")
        st.write(answer)

        
        st.subheader("Supporting Sources")

        pages = set()

        for doc in docs:
            page = doc.metadata.get("page", "Unknown")
            pages.add(page)

        st.write("Relevant pages:", list(pages))

        
        st.session_state.messages.append((query, answer))



if st.session_state.messages:

    st.subheader("Conversation History")

    for q, a in st.session_state.messages:
        st.markdown(f"**Q:** {q}")
        st.markdown(f"**A:** {a}")
        st.markdown("---")