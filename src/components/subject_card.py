
import streamlit as st
import html


def subject_card(name, code, section, stats=None, footer_callback=None):

    # Escape values for HTML safety
    name = html.escape(str(name))
    code = html.escape(str(code))
    section = html.escape(str(section))

    # Subject card HTML
    card_html = f"""
    <div style="
        background: white;
        border-left: 8px solid #10B981;
        padding: 25px;
        border-radius: 20px;
        border: 1px solid #d1d5db;
        margin-bottom: 20px;
        box-sizing: border-box;
        width: 100%;
    ">

        <h3 style="
            margin: 0;
            color: #1e293b;
            font-size: 1.5rem;
            font-weight: 600;
        ">
            {name}
        </h3>

        <p style="
            color: #64748b;
            margin: 10px 0;
            font-size: 0.95rem;
        ">
            Code:

            <span style="
                background: #D1FAE5;
                color: #047857;
                padding: 2px 8px;
                border-radius: 5px;
                font-weight: 600;
            ">
                {code}
            </span>

            | Section: {section}
        </p>
    """

    # Display statistics
    if stats:

        card_html += """
        <div style="
            display: flex;
            gap: 8px;
            flex-wrap: wrap;
            margin-top: 12px;
        ">
        """

        for icon, label, value in stats:

            icon = html.escape(str(icon))
            label = html.escape(str(label))
            value = html.escape(str(value))

            card_html += f"""
            <div style="
                background: #ECFDF5;
                color: #047857;
                padding: 6px 12px;
                border-radius: 10px;
                font-size: 0.9rem;
                display: inline-flex;
                align-items: center;
                gap: 5px;
            ">
                {icon}
                <b>{value}</b>
                {label}
            </div>
            """

        card_html += "</div>"

    # Close card
    card_html += "</div>"

    # Render HTML directly
    st.html(card_html)

    # Footer callback
    if footer_callback:
        footer_callback()
