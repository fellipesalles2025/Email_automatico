#!/usr/bin/env python
# coding: utf-8

# In[ ]:


import smtplib
import email.message

def enviar_email():  
    corpo_email = """
    <p>Hello world</p>
    <p>Esse é o meu email automático</p>
    """

    msg = email.message.Message()
    msg['Subject'] = "Teste"
    msg['From'] = 'teste@gmail.com'
    msg['To'] = 'teste@gmail.com'
    password = 'ezcgcjkdsrmacjbw' 
    msg.add_header('Content-Type', 'text/html')
    msg.set_payload(corpo_email )

    s = smtplib.SMTP('smtp.gmail.com: 587')
    s.starttls()
    # Login Credentials for sending the mail
    s.login(msg['From'], password)
    s.sendmail(msg['From'], [msg['To']], msg.as_string().encode('utf-8'))
    print('Email enviado')


# In[ ]:


enviar_email()

