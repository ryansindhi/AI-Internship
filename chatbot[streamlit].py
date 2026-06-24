import streamlit as st
from google import genai

st.title("The All Knowing Orb")

# Initialize client
client = genai.Client(api_key="AQ.Ab8RN6LOYsm6XHmjyOgnYop2x1ST84cEFZe1pAesPKrz_OQPjQ")

# Clear, native prompt box at the bottom
if prompt := st.chat_input("Ask a question:"):
    
    #Question
    with st.chat_message("user"):
        st.write(prompt)

    #Answer    
    with st.chat_message("assistant"):
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt   
        )
        st.write(response.text)