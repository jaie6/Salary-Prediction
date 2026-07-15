import streamlit as st
import pickle
import pandas as pd

# 1. Load the pre-trained Decision Tree model
# Make sure 'best_model.pkl' is uploaded to your GitHub repository along with this file!
with open('best_model.pkl', 'rb') as file:
    model = pickle.load(file)

# 2. Build the Web Interface
st.title("Salary Prediction App")
st.write("Enter your years of experience below to predict your estimated salary.")

# 3. User Input Field
years_experience = st.number_input(
    "Years of Experience:", 
    min_value=0.0, 
    max_value=50.0, 
    value=1.0, 
    step=0.1
)

# 4. Make Prediction when the user clicks the button
if st.button("Predict Salary"):
    # Match the exact feature structure expected by your model
    input_data = pd.DataFrame({'YearsExperience': [years_experience]})
    
    # Run prediction
    prediction = model.predict(input_data)
    
    # Output display
    st.success(f"The predicted salary is: **${prediction[0]:,.2f}**")
