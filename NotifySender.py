# -*- coding: utf-8 -*-
import smtplib
from email.mime.text import MIMEText

import log
import SmtpConfig

smtp_obj = smtplib.SMTP(SmtpConfig.Host, SmtpConfig.Port)
smtp_obj.starttls()
smtp_obj.login(SmtpConfig.User, SmtpConfig.Passport)

def send_notify(subject, content, recievers):
    email_list = recievers.get("emails")
    if email_list and len(email_list) > 0:
        send_email_list(subject, content=content, email_list=email_list)

def send_email_list(subject, content, email_list):
    for email in email_list:
        msg = MIMEText(content)
        msg['Subject'] = subject
        msg['From'] = SmtpConfig.User
        msg['To'] = email
        smtp_obj.send_message(msg)
        log.i(f"send content to email {email}: {content}")
