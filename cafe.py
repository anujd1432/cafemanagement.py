import streamlit as st

# Define menu
menu = {
    'pizza': 40,
    'pasta': 50,
    'burger': 70,
    'salad': 20,
    'coffee': 80,
}

# Greet the user
st.title("Welcome to Our Restaurant!")
st.subheader("Menu")
for item, price in menu.items():
    st.write(f"{item.capitalize()} - Rs {price}")

# Initialize order total
order_total = 0
order_items = []

# Order Section
st.subheader("Place Your Order")
item_1 = st.selectbox("Select an item to order:", options=list(menu.keys()))

if item_1:
    if st.button(f"Add {item_1.capitalize()} to Order"):
        order_items.append(item_1)
        order_total += menu[item_1]
        st.success(f"'{item_1.capitalize()}' has been added to your order!")

# Display order summary
if order_items:
    st.subheader("Your Order Summary:")
    for item in order_items:
        st.write(f"- {item.capitalize()}: Rs {menu[item]}")

    st.write(f"\nTotal amount: Rs {order_total}")

# Option to add another item or finish order
add_another = st.radio("Do you want to add another item?", ('Yes', 'No'))
if add_another == 'No':
    st.write(f"Your total bill is Rs {order_total}")
    feedback = st.radio("Was your experience good?", ('Yes', 'No'))

    if feedback == 'Yes':
        liked_item = st.text_input("What did you like?")
        if liked_item:
            st.write("Thank you for your positive feedback!")
    else:
        reason = st.text_input("What went wrong? Please let us know.")
        if reason:
            st.write(f"Thanks for your feedback! We will improve: {reason}")
