
from operator import truediv
from time import sleep
import streamlit as st
import psutil
import pandas
import time
import altair as alt
import socket

from click import pause

cpu_data = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
ram_data = [0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0]
disc_nr: int = 0

def CPU_Metrics(cpu_usage, placeholder):
    cpu_data.pop(0)
    cpu_data.append(cpu_usage)

    df = pandas.DataFrame({
        "sample": range(len(cpu_data)),
        "cpu": cpu_data
    })

    chart = alt.Chart(df).mark_line().encode(
        x=alt.X("sample:Q", axis=alt.Axis(labels=False)),
        y=alt.Y("cpu:Q", title="CPU usage (%)", scale=alt.Scale(domain=[0, 100]))
    )

    placeholder.altair_chart(chart, width="stretch")

def RAM_Metrics(ram_usage, placeholder):
    ram_data.pop(0)
    ram_data.append(ram_usage)

    df = pandas.DataFrame({
        "sample": range(len(ram_data)),
        "ram": ram_data
    })

    chart = alt.Chart(df).mark_line().encode(
        x=alt.X("sample:Q", axis=alt.Axis(labels=False)),
        y=alt.Y("ram:Q", title="RAM usage (%)", scale=alt.Scale(domain=[0, 100]))
    )

    placeholder.altair_chart(chart, width="stretch")

def get_disc_chart(disc):
    disc_metric = psutil.disk_usage(disc)

    free = round(disc_metric.free / (1024 ** 3), 2)
    used = round(disc_metric.used / (1024 ** 3), 2)

    df = pandas.DataFrame({
        "category": [f"Free {free} GB", f"Used {used} GB"],
        "value": [disc_metric.free, disc_metric.used],
    })

    df["gb"] = df["value"] / (1024 ** 3)
    df["label"] = df["gb"].round(1).astype(str) + " GB"

    base = alt.Chart(df).encode(
        theta=alt.Theta("value:Q", stack=True),
        color=alt.Color(
            "category:N",
            scale=alt.Scale(
                domain=[f"Free {free} GB", f"Used {used} GB"],
                range=["#22c55e", "#ef4444"]
            )
        ),
        tooltip=[
            "category:N",
            alt.Tooltip("gb:Q", format=".1f", title="GB")
        ]
    )

    donut = base.mark_arc(innerRadius=60, outerRadius=150)

    text = base.mark_text(
        radius=85,
        size=12,
        color="white"
    ).encode(
        text="label:N"
    )

    return (donut + text).properties(width=320, height=320)

def all_discs_metrics(placeholder):
    global disc_nr

    discs = psutil.disk_partitions()
    Discs_Elements_list = []

    container_list = []

    if(disc_nr  != len(discs)):
        placeholder.empty()
        sleep(0.1)

        disc_nr   = len(discs)
    with placeholder.container():
        for i, disc in enumerate(discs):
            with st.container():
                st.subheader(f"{disc.device} Drive")
                st.write(f"Drive Type: {disc.fstype}")
                chart = get_disc_chart(disc.mountpoint)
                st.altair_chart(chart, use_container_width=True)


def all_interfaces_metrics(placeholder):
    interface_list = psutil.net_if_stats()
    interface_addr_list = psutil.net_if_addrs()

    placeholder.empty()

    with placeholder.container():
        for name, stats in interface_list.items():
            addresses =  interface_addr_list.get(name,[])
            interface_metrics(name,stats, addresses)

def interface_metrics(name, stats, addresses):
   with st.container():
        st.subheader(f"Interface name: {name}")
        if stats.isup:
            st.write("Interface Up 🟩")
            st.write(f"Speed: {stats.speed} Mb/s")
            for addr in addresses:
                if addr.family == socket.AF_INET:

                        st.write(f"Address IP: {addr.address}")
        else:
            st.write("Interface Down 🟥")
            st.write(f"Speed: N/A")
            st.write(f"Address IP: N/A")