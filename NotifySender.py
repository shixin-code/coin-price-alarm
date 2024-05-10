# -*- coding: utf-8 -*-
import log

def send_notify(content, receivers):
    email_list = receivers.get("emails")
    if len(email_list) > 0:
        send_email_list(content=content, email_list=email_list)

def send_email_list(content, email_list):
    for email in email_list:
        log.i(f"send content to email {email}: {content}")
