"""Screen ke chhote hisse (header, sidebar, result)."""

import streamlit as st

RED, GREEN = "#F07167", "#5CC8A1"


def header():
    st.markdown(
        '<div class="hero"><h1>Brain Tumor MRI Classifier</h1>'
        "<p>Upload a brain MRI scan and check it with the CNN model.</p></div>",
        unsafe_allow_html=True,
    )


def sidebar(metrics):
    with st.sidebar:
        st.subheader("About the model")
        if metrics:
            st.metric("Held-out validation accuracy", f"{metrics['validation_accuracy']:.1%}")
            st.caption(
                "Measured across the test split. It is not the accuracy or "
                "certainty for an individual image."
            )
        st.subheader("Credits")
        st.markdown("Abdul Hafeez  \nMahnoor Shahid  \nBushra Aijaz")


def empty_result():
    st.markdown(
        '<div class="empty">Your result will appear here.<br>'
        "Choose a scan, then select Check MRI.</div>",
        unsafe_allow_html=True,
    )


def _bar(name, value, color):
    return (
        f'<div class="bar-label"><span>{name}</span><span>{value:.1%}</span></div>'
        f'<div class="bar" style="--tone:{color}"><div style="width:{value * 100:.1f}%"></div></div>'
    )


def result(label, confidence, probabilities):
    title, color = ("Tumor detected", RED) if label == 1 else ("No tumor detected", GREEN)
    st.markdown(
        f'<div class="result" style="--tone:{color}"><h2>{title}</h2>'
        f'<div class="score">{confidence:.1%}</div><span>Model confidence</span></div>'
        + _bar("No tumor", float(probabilities[0]), GREEN)
        + _bar("Tumor", float(probabilities[1]), RED),
        unsafe_allow_html=True,
    )
