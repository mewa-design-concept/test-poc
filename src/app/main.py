import streamlit as st


def main():
    st.set_page_config(page_title="Test POC", page_icon="🚀")

    st.title("🚀 Test POC App")
    st.write("Welcome to your Streamlit app!")

    name = st.text_input("Enter your name:", placeholder="Your name")
    if name:
        st.success(f"Hello, {name}! 👋")

    st.divider()

    count = st.slider("Pick a number:", 0, 100, 50)
    st.write(f"You selected: **{count}**")

    if st.button("Click me!"):
        st.balloons()


if __name__ == "__main__":
    main()
