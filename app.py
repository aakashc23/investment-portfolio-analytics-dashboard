import streamlit as st

st.set_page_config(layout="wide", page_title="Global Investment Portfolio Analytics")

st.title("Global Investment Portfolio Analytics")
st.markdown("A live, end-to-end data analytics platform tracking 12 government-backed stocks across 4 sectors and 3 regions, with INR-adjusted currency returns for Indian investors.")

# Embed the Power BI report using an iframe
power_bi_url = "https://app.powerbi.com/view?r=eyJrIjoiMWI2NDBjMGMtNjY3Yy00ZTMzLTkwNjktNThmYjdmNWE4YTYzIiwidCI6ImZlZjEwZjBjLTVkY2MtNDU5OC05N2VkLTY2M2MyYmNlNDJhNSJ9"

st.components.v1.iframe(power_bi_url, width=1200, height=800, scrolling=True)

st.markdown("---")
st.markdown("**Author:** Aakash Chaurasia | [LinkedIn](https://www.linkedin.com/in/aakashchaurasia23ac/) | [GitHub](https://github.com/aakashc23)")
