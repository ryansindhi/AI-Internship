#VIRTUAL PET ULTRA PRO MAX (aka v2)

import streamlit as st
import random

#SESSION STATE
if "initialized" not in st.session_state:
    st.session_state.initialized = False
    st.session_state.name = "Your Pet"
    st.session_state.happiness = 5
    st.session_state.hunger = 5
    st.session_state.energy = 5
    st.session_state.message = "Welcome! Name your pet to begin."
    st.session_state.msg_type = "info" # Can be info, success, warning, or error

def clamp_stats():
    st.session_state.hunger = max(0, min(10, st.session_state.hunger))
    st.session_state.energy = max(0, min(10, st.session_state.energy))
    st.session_state.happiness = max(0, min(10, st.session_state.happiness))

#PET CREATION SCREEN
if not st.session_state.initialized:
    st.title("🐾 Virtual Pet Simulator")
    
    pet_name = st.text_input("What is your pet's name?", placeholder="e.g., Tom, Tommy, Sir Thompson XII")
    
    if st.button("Adopt Pet", type="primary"):
        if pet_name.strip():
            st.session_state.name = pet_name.strip()
            st.session_state.initialized = True
            st.session_state.message = f"{st.session_state.name} has been adopted! Take good care of them."
            st.session_state.msg_type = "success"
            st.rerun()
        else:
            st.error("Please enter a valid name for your pet.")

#MAIN GAMEPLAY LOOP
else:
    st.title(f"🐾 {st.session_state.name}'s Home")

    #STATUS DISPLAY
    
    st.sidebar.header(f"📊 {st.session_state.name}'s Stats")
    
    
    st.sidebar.write("**Hunger**")
    st.sidebar.progress(st.session_state.hunger / 10.0)
    st.sidebar.caption(f"Current Value: {st.session_state.hunger} / 10")
    
    st.sidebar.write("**Energy**")
    st.sidebar.progress(st.session_state.energy / 10.0)
    st.sidebar.caption(f"Current Value: {st.session_state.energy} / 10")
    
    st.sidebar.write("**Happiness**")
    st.sidebar.progress(st.session_state.happiness / 10.0)
    st.sidebar.caption(f"Current Value: {st.session_state.happiness} / 10")

    
    #INTERACTION
    st.write("### What would you like to do?")
    
    col1, col2, col3, col4 = st.columns(4)

    #[1] Feed Pet
    with col1:
        if st.button("🍖 Feed", use_container_width=True):
            st.session_state.hunger -= 2
            st.session_state.energy += 2
            clamp_stats()
            st.session_state.message = f"You fed {st.session_state.name}! They feel energized."
            st.session_state.msg_type = "success"
            st.rerun()

    #[2] Play With Pet
    with col2:
        if st.button("⚽ Play", use_container_width=True):
            st.session_state.happiness += 2
            st.session_state.hunger += 1
            st.session_state.energy -= 2
            clamp_stats()
            st.session_state.message = f"{st.session_state.name} had fun playing with you and feels happier!"
            st.session_state.msg_type = "success"
            st.rerun()

    #[3] Let Pet Rest
    with col3:
        if st.button("💤 Sleep", use_container_width=True):
            st.session_state.hunger += 1
            st.session_state.energy += random.randint(2, 4)
            clamp_stats()
            st.session_state.message = f"{st.session_state.name} took a restful nap."
            st.session_state.msg_type = "success"
            st.rerun()

    #[5] Exit
    with col4:
        if st.button("👋 Reset Game", use_container_width=True):
            st.session_state.clear()
            st.rerun()

    #WARNINGS
    if st.session_state.hunger >= 8:
        st.warning(f"⚠️ **ATTENTION!** {st.session_state.name} is getting very hungry. Please feed them.")
    if st.session_state.happiness <= 2:
        st.warning(f"⚠️ **ATTENTION!** {st.session_state.name} is feeling sad. Please play with them.")
    if st.session_state.energy <= 2:
        st.warning(f"⚠️ **ATTENTION!** {st.session_state.name} is getting very tired. Let them sleep.")

    #LOG 
    st.divider()
    if st.session_state.msg_type == "success":
        st.success(st.session_state.message)
    else:
        st.info(st.session_state.message)