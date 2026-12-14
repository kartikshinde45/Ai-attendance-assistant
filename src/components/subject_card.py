
import streamlit as st
import html
import textwrap


def subject_card(name, code, section, stats=None, footer_callback=None):

    name = html.escape(str(name))
    code = html.escape(str(code))
    section = html.escape(str(section))

    card_html = f"""
    <div style="
        background: white;
        border-left: 8px solid #10B981;
        padding: 25px;
        border-radius: 20px;
        border: 1px solid black;
        margin-bottom: 20px;
    ">
        <h3 style="
            margin: 0;
            color: #1e293b;
            font-size: 1.5rem;
        ">{name}</h3>

        <p style="color: #64748b; margin: 10px 0;">
            Code:
            <span style="
                background: #D1FAE5;
                color: #047857;
                padding: 2px 8px;
                border-radius: 5px;
            ">{code}</span>
            | Section: {section}
        </p>
    """

    if stats:
        card_html += """
        <div style="display: flex; gap: 8px; flex-wrap: wrap;">
        """

        for icon, label, value in stats:
            card_html += f"""
            <div style="
                background: #10B98115;
                padding: 5px 12px;
                border-radius: 12px;
                font-size: 0.9rem;
            ">
                {html.escape(str(icon))}
                <b>{html.escape(str(value))}</b>
                {html.escape(str(label))}
            </div>
            """

        card_html += "</div>"

    card_html += "</div>"

    # Remove unwanted indentation
    card_html = textwrap.dedent(card_html).strip()

    # Render HTML
    st.markdown(card_html, unsafe_allow_html=True)

    if footer_callback:
        footer_callback()
