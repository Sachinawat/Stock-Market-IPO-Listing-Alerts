# email_utils.py
import smtplib

EMAIL = "awatisachin111@gmail.com"
APP_PASSWORD ="jmdgtlxhgghgfoal"

def send_email(data, receiver):
    subject = f"New NSE Listing: {data['company']}"
    body = f"""
Company: {data['company']}
Price: ₹{data['price']}
Time: {data['time']}
Industry: {data['industry']}
"""

    message = f"Subject: {subject}\n\n{body}"

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()
    server.login(EMAIL, APP_PASSWORD)
    server.sendmail(EMAIL, receiver, message)
    server.quit()