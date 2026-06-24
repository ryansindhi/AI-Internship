from google import genai
import streamlit as st


st.title("🤡 AI Joke Generator")


q = st.text_input("What should the joke be about?", placeholder="e.g., programming, cats")

#BUTTON
if st.button("Generate Joke"):
    if q.strip():  
        
        #Check 
        with st.spinner("Thinking of a funny one..."):
            
            
            client = genai.Client(api_key="AQ.Ab8RN6LOYsm6XHmjyOgnYop2x1ST84cEFZe1pAesPKrz_OQPjQ")
            
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=(f"Tell me a joke about {q}")
            )
            
            
            st.success("Here is your joke:")
            st.write(response.text)
    else:
        st.warning("Please type a topic first!")