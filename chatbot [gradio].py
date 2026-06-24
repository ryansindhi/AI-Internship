#TO BE TRIED WITH GRADIO ON COLAB

import gradio as gr 


#QUESTIONS&ANSWERS
qa = {
    "hi": "Hello. What would you like to know?",
    "hello": "Hello. What would you like to know?",
    "bye": "Bye! Have a nice day ahead.",
    "thanks": "No Problem! I'll be here if you need any help.",
    "how hot is it today?": "38 Degrees Celsius",
    "will it rain today": "No",
    "will it snow today?": "No",
    "what's the weather for today": "It is going to be hot with temperatures reaching around 42 Degrees Celsius in the afternoon with the average temperature of the day being 38 Degrees Celsius. Chances of rain are meagre (2.34%). Clouds are expected at 9 P.M."
}

def chatbot(q):
    
    q_clean = q.strip().lower()
    
    #ERROR
    if q_clean in qa:
        return qa[q_clean]

    else:
        return "Sorry, I can only understand specific questions."

#LAUNCH GRADIO
gr.Interface(
    fn=chatbot, 
    inputs=gr.Textbox(label="Ask WeatherBot:"), 
    outputs=gr.Textbox(label="WeatherBot's Response"), 
    title="WeatherBot"
).launch()



