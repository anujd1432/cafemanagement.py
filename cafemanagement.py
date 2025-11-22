import streamlit as st
import time

# Define the menu with items and prices
menu = {
    'Pizza': 40,
    'Pasta': 50,
    'Burger': 70,
    'Salad': 20,
    'Coffee': 80,
}

# Styling with a custom header image (replace with your own URL)
st.set_page_config(page_title="Cafe Management", page_icon="🍕", layout="wide")
st.markdown("""
    <style>
        .css-18e3th9 {
            background-color: #ff6600;
            color: white;
            font-size: 24px;
            padding: 10px;
            border-radius: 10px;
            text-align: center;
        }
    </style>
""", unsafe_allow_html=True)

# Page Header
st.title("🍽️ Welcome to Our Café!")
st.markdown("### We serve the best food in town! Choose from our menu below:")

# Sidebar with categories and search functionality
st.sidebar.header("Browse Menu")
menu_category = st.sidebar.radio("Select a category", ['All', 'Pizzas', 'Pasta', 'Burgers', 'Drinks'])
if menu_category == 'All':
    available_items = menu
else:
    # Simulated filtering based on category (for demonstration purposes)
    available_items = {k: v for k, v in menu.items() if k.lower() in menu_category.lower()}

# Show the menu with price list
for item, price in available_items.items():
    st.write(f"**{item}**: Rs {price}")

# Initialize session state for order (to persist across reruns)
if 'order_items' not in st.session_state:
    st.session_state['order_items'] = []
if 'order_total' not in st.session_state:
    st.session_state['order_total'] = 0

# Cart management: Add item to cart
st.subheader("🛒 Your Order")
item_to_order = st.selectbox("Select an item", options=list(available_items.keys()))
quantity = st.number_input("Quantity", min_value=1, value=1)

if st.button("Add to Order"):
    if item_to_order and quantity > 0:
        # Add item to session state (cart)
        st.session_state['order_items'].append((item_to_order, quantity))
        st.session_state['order_total'] += menu[item_to_order] * quantity
        st.success(f"{quantity} x {item_to_order} added to your cart!")

# Cart Display
if st.session_state['order_items']:
    st.write("### Your Cart:")
    for index, (item, quantity) in enumerate(st.session_state['order_items']):
        st.write(f"{item} x {quantity} = Rs {menu[item] * quantity}")

    st.write(f"**Total**: Rs {st.session_state['order_total']}")
    remove_item = st.selectbox("Remove an item from the cart", options=[item[0] for item in st.session_state['order_items']])

    if st.button(f"Remove {remove_item} from Cart"):
        for i, (item, quantity) in enumerate(st.session_state['order_items']):
            if item == remove_item:
                st.session_state['order_items'].remove((item, quantity))
                st.session_state['order_total'] -= menu[item] * quantity
                st.success(f"'{remove_item}' has been removed from your cart!")
                break

# Order Summary
st.write(f"### Total Amount: Rs {st.session_state['order_total']}")

# Order Confirmation
if st.session_state['order_items']:
    with st.form(key="checkout_form"):
        st.subheader("Complete Your Order")
        payment_method = st.radio("Choose Payment Method", ["Cash on Delivery", "Online Payment"])
        submit_button = st.form_submit_button("Place Order")

        if submit_button:
            st.write("🎉 Order Placed Successfully! Thank you for choosing us!")
            st.write(f"**Total**: Rs {st.session_state['order_total']}")
            st.write(f"Payment Method: {payment_method}")
            st.balloons()  # Celebration on successful order placement
            # Reset the order after submission
            st.session_state['order_items'] = []
            st.session_state['order_total'] = 0
        else:
            st.warning("Please complete your order before submitting.")

# Extra Customization: You can add custom images, links, etc.
st.sidebar.image("https://via.placeholder.com/150", caption="Café Image", use_column_width=True)

