"""Streamlit entry point for the Adaptive AI Maths Tutor."""

import streamlit as st


def main() -> None:
    """Render the initial application page."""
    st.set_page_config(
        page_title="Adaptive AI Maths Tutor",
        page_icon="📘",
    )

    st.title("Adaptive AI Maths Tutor")
    st.write(
        "A reliable and explainable maths learning application "
        "built with Python and Streamlit."
    )
    st.info("Project foundation is working successfully.")


if __name__ == "__main__":
    main()
