import streamlit as st
import smtplib
import ssl
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

# Set page configuration
st.set_page_config(page_title="Recruiter Bot", layout="wide")

st.title("Recruiter Bot Administration")

# Cloud-based secrets management
# These must be set in the Streamlit Cloud "Secrets" section
try:
    icloud_email = st.secrets["icloud_email"]
    icloud_password = st.secrets["icloud_password"]
except Exception as e:
    st.error("Secrets not found. Please configure them in the Streamlit Cloud dashboard.")
    st.stop()

# Email template definition
website_link = "https://your-github-username.github.io/cj-showcase/"
x_account_link = "https://x.com/Christo8577715"
showcase_info = "Albion Showcase on June 24, 2026"
csb_mention = "My verified metrics and performance data will be officially tracked."

body_template = f"""Dear Coach,

I am writing to express my interest in your program. 
{csb_mention}

You can view my showcase details here: {website_link}
Follow my progress: {x_account_link}

Best regards,
Christopher Porter Jr."""

def send_email(to_email, subject, body):
    msg = MIMEMultipart()
    msg['From'] = icloud_email
    msg['To'] = to_email
    msg['Subject'] = subject
    msg.attach(MIMEText(body, 'plain'))

    # iCloud SMTP configuration
    context = ssl.create_default_context()
    with smtplib.SMTP('smtp.mail.me.com', 587) as server:
        server.starttls(context=context)
        server.login(icloud_email, icloud_password)
        server.send_message(msg)
    return True

# Simple interface for testing in the cloud
st.header("Phase 1: Test Email")
test_email = st.text_input("Enter personal email to test:")
if st.button("Send Test Email"):
    try:
        send_email(test_email, "Baseball Prospect: Chris Porter Jr.", body_template)
        st.success(f"Email sent successfully to {test_email}!")
    except Exception as e:
        st.error(f"Error sending email: {e}")
