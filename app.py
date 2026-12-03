import streamlit as st

st.set_page_config(page_title="GenAI App Deployment", page_icon="🚀")

st.title("GenAI Assistant App")
st.write("Deployed on Streamlit Cloud and Hugging Face Spaces.")

prompt = st.text_area("Enter your prompt or question:", placeholder="Ask something...")
tone = st.selectbox("Response style", ["Concise", "Detailed", "Beginner-friendly"])

if st.button("Generate Response"):
    if not prompt.strip():
        st.warning("Please enter a prompt first.")
    else:
        st.success("Response generated!")
        st.write(f"**Style:** {tone}")
        st.write(f"**Input received:** {prompt.strip()}")
        st.info("Connect your model or API inference logic here before production use.")