import streamlit as st

st.set_page_config(
    page_title="Interactive Calculator",
    page_icon="🧮"
)

st.title("🧮 Interactive Calculator")
st.write("Welcome to my Python Calculator!")
st.write("Calculate and convert units easily.")

operation = st.selectbox(
    "Choose an Operation",
    [
        "Addition",
        "Subtraction",
        "Multiplication",
        "Division",
        "KM to Miles",
        "Celsius to Fahrenheit",
        "KG to Pounds"
    ]
)

if operation in [
    "Addition", "Subtraction",
    "Multiplication", "Division"
]:
    st.subheader(operation)

    num1 = st.number_input("Enter First Number", value=0.0)
    num2 = st.number_input("Enter Second Number", value=0.0)

    if st.button("Calculate"):
        if operation == "Addition":
            result = num1 + num2
            st.success(f"Result: {result}")

        elif operation == "Subtraction":
            result = num1 - num2
            st.success(f"Result: {result}")

        elif operation == "Multiplication":
            result = num1 * num2
            st.success(f"Result: {result}")

        elif operation == "Division":
            if num2 == 0:
                st.error("Cannot divide by zero!")
            else:
                result = num1 / num2
                st.success(f"Result: {result}")

else:
    st.subheader(operation)

    value = st.number_input("Enter Value", value=0.0)

    if st.button("Convert"):
        if operation == "KM to Miles":
            result = value * 0.621371
            st.success(f"{value} KM = {result:.4f} Miles")

        elif operation == "Celsius to Fahrenheit":
            result = (value * 9/5) + 32
            st.success(f"{value}°C = {result:.2f}°F")

        elif operation == "KG to Pounds":
            result = value * 2.20462
            st.success(f"{value} KG = {result:.4f} Pounds")

st.divider()
st.caption("Developed using Python and Streamlit")
