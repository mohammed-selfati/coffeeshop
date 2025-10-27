import streamlit as st

# Initialize session state
if 'cart' not in st.session_state:
    st.session_state.cart = {}
if 'products' not in st.session_state:
    # Pre-fill some example products
    st.session_state.products = [
        {"id": 1, "name": "Espresso", "price": 2.5, "description": "Strong and bold coffee"},
        {"id": 2, "name": "Cappuccino", "price": 3.5, "description": "Coffee with steamed milk"},
        {"id": 3, "name": "Latte", "price": 4.0, "description": "Creamy coffee with milk"}
    ]
    st.session_state.next_id = 4

st.title("☕ Bean Bliss Coffee Shop")

# Sidebar admin
with st.sidebar.expander("Admin Panel"):
    st.subheader("Manage Products")
    admin_action = st.radio("Action:", ["Add New", "Edit Existing"])
    
    if admin_action == "Add New":
        name = st.text_input("Name")
        desc = st.text_area("Description")
        price = st.number_input("Price (CHF)", min_value=0.0, format="%.2f")
        if st.button("Add Product"):
            st.session_state.products.append({
                "id": st.session_state.next_id,
                "name": name,
                "description": desc,
                "price": price
            })
            st.session_state.next_id += 1
            st.success(f"Product '{name}' added!")
    
    elif admin_action == "Edit Existing":
        prod_options = {f"{p['id']}: {p['name']}": p for p in st.session_state.products}
        if prod_options:
            sel = st.selectbox("Select product to edit", list(prod_options.keys()))
            prod = prod_options[sel]
            new_name = st.text_input("Name", prod['name'])
            new_desc = st.text_area("Description", prod['description'])
            new_price = st.number_input("Price (CHF)", min_value=0.0, value=float(prod['price']), format="%.2f")
            if st.button("Update Product"):
                prod['name'] = new_name
                prod['description'] = new_desc
                prod['price'] = new_price
                st.success(f"Product '{new_name}' updated!")
            if st.button("Delete Product"):
                st.session_state.products.remove(prod)
                st.success(f"Product '{prod['name']}' deleted!")

# Show menu
st.subheader("Menu")
cols = st.columns(3)
for i, product in enumerate(st.session_state.products):
    with cols[i % 3]:
        st.markdown(f"**{product['name']}** - CHF {product['price']:.2f}")
        st.caption(product['description'])
        if st.button(f"Add to Cart {product['name']}", key=f"add_{product['id']}"):
            st.session_state.cart[product['id']] = st.session_state.cart.get(product['id'], 0) + 1
            st.success(f"Added {product['name']} to cart!")

# Show cart
st.subheader("🛒 Cart")
if st.session_state.cart:
    total = 0
    for pid, qty in st.session_state.cart.items():
        prod = next(p for p in st.session_state.products if p['id'] == pid)
        line_total = prod['price'] * qty
        total += line_total
        st.write(f"{prod['name']} x {qty} = CHF {line_total:.2f}")
        if st.button(f"Remove {prod['name']}", key=f"rm_{pid}"):
            del st.session_state.cart[pid]
            st.experimental_rerun()
    st.markdown(f"**Total: CHF {total:.2f}**")
else:
    st.write("Cart is empty.")
