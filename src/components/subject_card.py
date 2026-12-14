
import streamlit as st
from html import escape


def subject_card(name, code, section, stats=None, footer_callback=None):

    # Escape dynamic text before inserting it into HTML
    name = escape(str(name))
    code = escape(str(code))
    section = escape(str(section))

    html = f"""
        <style>
            .subject-card {
                background: #FBF8F1;
                border-left: 8px solid #10B981;
                padding: 25px;
                border-radius: 12px;
                border: 1px solid #C9BFA6;
                border-left: 8px solid #10B981;
                margin-bottom: 20px;
                box-sizing: border-box;
                width: 100%;
                overflow-wrap: anywhere;
            }

            .subject-card h3 {
                margin: 0;
                color: #1e293b;
                font-size: 1.5rem;
            }

            .subject-card p {
                color: #64748b;
                margin: 10px 0;
            }

            .subject-stats {
                display: flex;
                gap: 8px;
                flex-wrap: wrap;
            }

            .subject-stat {
                background: #10B98115;
                padding: 5px 12px;
                border-radius: 12px;
                font-size: 0.9rem;
                overflow-wrap: anywhere;
            }

            @media (max-width: 768px) {
                .subject-card {
                    padding: 15px;
                    margin-bottom: 14px;
                }

                .subject-card h3 {
                    font-size: 1.25rem;
                }

                .subject-card p {
                    font-size: 1rem;
                }

                .subject-stat {
                    font-size: 0.85rem;
                    padding: 5px 9px;
                }
            }

        </style>

        <div class="subject-card">

            <h3>{name}</h3>

            <p>
                Code:
                <span style="
                    background:#D1FAE5;
                    color:#047857;
                    padding:2px 8px;
                    border-radius:5px;
                ">{code}</span>

                | Section: {section}
            </p>
    """

    if stats:

        html += '<div class="subject-stats">'

        for icon, label, value in stats:

            safe_icon = escape(str(icon))
            safe_label = escape(str(label))
            safe_value = escape(str(value))

            html += f"""
                <div class="subject-stat">
                    {safe_icon}
                    <b>{safe_value}</b>
                    {safe_label}
                </div>
            """

        html += "</div>"

    html += "</div>"

    st.markdown(html, unsafe_allow_html=True)

    # Existing callback functionality
    if footer_callback:
        footer_callback()
