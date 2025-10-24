from bs4 import BeautifulSoup
import requests
import smtplib
import time
import datetime


url='https://www.amazon.com/-/ar/dp/B0DPGPMPDH/ref=sr_1_2?crid=Z7AJX9O6FD27&dib=eyJ2IjoiMSJ9.2O3-Lh-vJ5n2cWJE6VSBJVm4ZRYRdGGeYyj6ycRi8-PIxyh8EJrdQFjPTcjRngJ9iR5AZhjgeoqd-pR42WKcD0PEPtAKPR69OYAWMszaWVIkNokRHCreUxR3ujIXnNwxvrAI5o42vlztJrARSJEcpu3UIy7GDow6e_eD30ov10lWz2jJmRCT4S-e-mbTY-eK_BEqUA29lGyfj8Wvec3L6NWah4nIu_MLOhGTreaJgKI.lk7QrgzwScxJzZSa1sILhpOnW9lf-ER4o6SW7kqKF0Q&dib_tag=se&keywords=data%2Banalyst%2Btshirt&qid=1761307683&sprefix=data%2Bana%2Caps%2C546&sr=8-2'

headers={ "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36 Edg/141.0.0.0"}

page=requests.get(url,headers=headers)

Soup1=BeautifulSoup(page.content,'html.parser')

Soup2=BeautifulSoup(Soup1.prettify(),"html.parser")

Soup1

title=Soup2.find(id='productTitle').get_text()


price=Soup2.find(id='price').get_text()


price=price.strip()[1:]
title=title.strip()



today = datetime.date.today()

print(today)

header=['Title','Price','Date']

data=[title,price,today]

type(data)


import csv
with open ('AmazonScript.csv','w',newline='',encoding='UTF8') as f:
    writer=csv.writer(f)
    
    writer.writerow(header)
    writer.writerow(data)




with open ('AmazonScript.csv','a+',newline='',encoding='UTF8') as f:
    writer=csv.writer(f)
    writer.writerow(data)
    
    if(price < 14):
        send_mail
    
    
def check_price():

    url='https://www.amazon.com/-/ar/dp/B0DPGPMPDH/ref=sr_1_2?crid=Z7AJX9O6FD27&dib=eyJ2IjoiMSJ9.2O3-Lh-vJ5n2cWJE6VSBJVm4ZRYRdGGeYyj6ycRi8-PIxyh8EJrdQFjPTcjRngJ9iR5AZhjgeoqd-pR42WKcD0PEPtAKPR69OYAWMszaWVIkNokRHCreUxR3ujIXnNwxvrAI5o42vlztJrARSJEcpu3UIy7GDow6e_eD30ov10lWz2jJmRCT4S-e-mbTY-eK_BEqUA29lGyfj8Wvec3L6NWah4nIu_MLOhGTreaJgKI.lk7QrgzwScxJzZSa1sILhpOnW9lf-ER4o6SW7kqKF0Q&dib_tag=se&keywords=data%2Banalyst%2Btshirt&qid=1761307683&sprefix=data%2Bana%2Caps%2C546&sr=8-2'

    headers={ "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Safari/537.36 Edg/141.0.0.0"}

    page=requests.get(url,headers=headers)

    Soup1=BeautifulSoup(page.content,'html.parser')

    Soup2=BeautifulSoup(Soup1.prettify(),"html.parser")

    Soup1

    title=Soup2.find(id='productTitle').get_text()


    price=Soup2.find(id='price').get_text()


    price=price.strip()[1:]
    title=title.strip()



    today = datetime.date.today()

    print(today)

    header=['Title','Price','Date']

    data=[title,price,today] 
    
    with open ('AmazonScript.csv','a+',newline='',encoding='UTF8') as f:
        writer=csv.writer(f)
        writer.writerow(data)


while (True):
   check_price()
   time.sleep(86400)    
    
    
    
import pandas as pd

df =pd.read_csv('AmazonScript.csv')    




def send_mail():
# إعدادات الإيميل      
      sender_email = "your_email@gmail.com"
      receiver_email = "your_email@gmail.com"
      password = "your_app_password"  # استخدم كلمة مرور التطبيقات من إعدادات Gmail

# محتوى الرسالة      
      subject = "تنبيه من السكريبت"
      body = " حدث شيء يستدعي التنبيه!"

# تنسيق الرسالة يدويًا      
      message = f"Subject: {subject}\n\n{body}"

     try:
        server = smtplib.SMTP("smtp.gmail.com", 587)
        server.starttls()
        server.login(sender_email, password)
        server.sendmail(sender_email, receiver_email, message)
        server.quit()
        print(" تم إرسال الإيميل بنجاح")
    except Exception as e:
        print(" فشل إرسال الإيميل:", e)
