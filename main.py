from operator import truediv
from time import sleep
import streamlit as st
import psutil
import pandas
import time
import altair as alt
from pandas import interval_range
from streamlit.delta_generator import DeltaGenerator

import Chart
from style import set_style
import Chart as charts
import ui

set_style()

cpu_usage=0
ram_usage=0


#website begins here

ui.centered_title("Server Monitor")


left_space, main, right_space = st.columns([1, 50, 1])

with ((main)):
    row1 = st.container(key="cpu-ram-section")
    row2 = st.container(key="drives-section")
    row3 = st.container()

with row1:
    st.subheader("CPU and RAM" )
    with st.container():
        with st.container(key = "cpu-metric-container"):
            cpu_box = st.empty()
            cpu_placeholder = st.empty()
        with st.container(key = "ram-metric-container"):
            ram_box = st.empty()
            ram_placeholder = st.empty()

with row2:
    with st.container(key="column2"):
        with st.container(key="drives-title"):
            st.subheader("Drives")
        discs_placeholder = st.empty()

        # charts.all_discs_metrics()

with row3:
    with st.container(key="column3"):
        st.subheader("Interfaces")
        with st.container(key="interfaces_list"):
            interfaces_placeholder = st.empty()


while True:
    cpu_usage = psutil.cpu_percent(interval=1)
    ram_usage= psutil.virtual_memory().percent

    charts.CPU_Metrics(cpu_usage,cpu_placeholder)
    charts.RAM_Metrics(ram_usage,ram_placeholder)

    cpu_box.metric("CPU", f"{cpu_usage:.1f} %")
    ram_box.metric("RAM", f"{ram_usage:.1f} %")

    charts.all_discs_metrics(discs_placeholder)

    charts. all_interfaces_metrics(interfaces_placeholder)

    sleep(1)
