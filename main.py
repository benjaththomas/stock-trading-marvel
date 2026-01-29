import requests
import datetime as dt

stock_name = "TSLA"
stock_end_point = "https://www.alphavantage.co/query"
APIkey = "KFZBL69SRMHLE2O0"

news_end_point = "https://eventregistry.org/api/v1/article/getArticles"
news_api_key = "e3c76a93-c7a5-40ed-9109-b247dc29984d"

alpha_params =  {"function":"TIME_SERIES_DAILY",
                 "symbol":stock_name,
                 "apikey":APIkey
                }


response = requests.get(stock_end_point,params=alpha_params)
data = response.json()
print(data['Time Series (Daily)'])

date_list=[value for key,value in data['Time Series (Daily)'].items()]
yesterday_closingprice = date_list[0]['4. close']
daybeforeyesterday_closingprice = date_list[1]['4. close']

difference = round(float(yesterday_closingprice) - float(daybeforeyesterday_closingprice),2)

if difference>0.5:
    new_params = {"apiKey": news_api_key,
                  "keyword": "Tesla Inc"
                  }

    news_data = requests.get(news_end_point,params=new_params)
    print(news_data.status_code)
    print(news_data.text)
    news_full_data = news_data.json()
    print(news_full_data)