from flask import Flask, render_template, request # run the html code
app = Flask(__name__)

  
# indices_investing = {'NIFTY Midcap 100': 'cnx-midcap', 'NIFTY Smallcap 100': 'cnx-smallcap', 'Nifty 100': 'cnx-100',
# 'Nifty 100 Equal Weight': 'cnx-100-equal-weight', 'Nifty 200': 'cnx-200', 'Nifty 50': 's-p-cnx-nifty',
# 'Nifty 500': 's-p-cnx-500', 'Nifty Alpha 50': 'cnx-alpha', 'Nifty Auto': 'cnx-auto', 'Nifty Commodities': 'cnx-commodities',
# 'Nifty Dividend Opportunities 50': 'cnx-dividend-opportunities', 'Nifty Energy': 'cnx-energy', 'Nifty FMCG': 'cnx-fmcg',
# 'Nifty Financial Services': 'cnx-finance', 'Nifty High Beta 50': 'cnx-high-beta', 'Nifty IT': 'cnx-it',
# 'Nifty India Consumption': 'cnx-consumption', 'Nifty Infrastructure': 'cnx-infrastructure',
# 'Nifty Low Volatility 50': 'cnx-low-volaitility', 'Nifty MNC': 'cnx-mnc', 'Nifty Media': 'cnx-media',
# 'Nifty Metal': 'cnx-metal', 'Nifty Next 50': 'cnx-nifty-junior', 'Nifty PSE': 'cnx-pse', 'Nifty PSU Bank': 'cnx-psu-bank',
# 'Nifty Pharma': 'cnx-pharma', 'Nifty Realty': 'cnx-realty', 'Nifty Services Sector': 'cnx-service-sector'}

indices_investing = {'NIFTY 50': 9, 'NIFTY AUTO': 52, 'NIFTY BANK': 23, 'NIFTY ENERGY': 38, 'NIFTY FINANCIAL SERVICES': 47,
'NIFTY FINANCIAL SERVICES 25/50': 118, 'NIFTY FMCG': 39, 'NIFTY IT': 19, 'NIFTY MEDIA': 50, 'NIFTY METAL': 51,
'NIFTY PHARMA': 41, 'NIFTY PSU BANK': 43, 'NIFTY REALTY': 34, 'NIFTY PRIVATE BANK': 79, 'NIFTY HEALTHCARE INDEX': 123,
'NIFTY CONSUMER DURABLES': 122, 'NIFTY OIL &amp; GAS': 126}


@app.route("/")
def main():
    return render_template('index.html',indices=indices_investing.keys())

# @app.route("/index/<data>",methods=["GET","POST"])
# def endpoint():
#     return data(data)

@app.route("/index",methods=["GET","POST"])
def Nifty():

    from bs4 import BeautifulSoup as soup
    import requests as re
    import pandas as pd

    # indices_investing = {'NIFTY Midcap 100': 'cnx-midcap', 'NIFTY Smallcap 100': 'cnx-smallcap', 'Nifty 100': 'cnx-100',
    # 'Nifty 100 Equal Weight': 'cnx-100-equal-weight', 'Nifty 200': 'cnx-200', 'Nifty 50': 's-p-cnx-nifty',
    # 'Nifty 500': 's-p-cnx-500', 'Nifty Alpha 50': 'cnx-alpha', 'Nifty Auto': 'cnx-auto', 'Nifty Commodities': 'cnx-commodities',
    # 'Nifty Dividend Opportunities 50': 'cnx-dividend-opportunities', 'Nifty Energy': 'cnx-energy', 'Nifty FMCG': 'cnx-fmcg',
    # 'Nifty Financial Services': 'cnx-finance', 'Nifty High Beta 50': 'cnx-high-beta', 'Nifty IT': 'cnx-it',
    # 'Nifty India Consumption': 'cnx-consumption', 'Nifty Infrastructure': 'cnx-infrastructure',
    # 'Nifty Low Volatility 50': 'cnx-low-volaitility', 'Nifty MNC': 'cnx-mnc', 'Nifty Media': 'cnx-media',
    # 'Nifty Metal': 'cnx-metal', 'Nifty Next 50': 'cnx-nifty-junior', 'Nifty PSE': 'cnx-pse', 'Nifty PSU Bank': 'cnx-psu-bank',
    # 'Nifty Pharma': 'cnx-pharma', 'Nifty Realty': 'cnx-realty', 'Nifty Services Sector': 'cnx-service-sector'}

    indices_investing = {'NIFTY 50': 9, 'NIFTY AUTO': 52, 'NIFTY BANK': 23, 'NIFTY ENERGY': 38, 'NIFTY FINANCIAL SERVICES': 47,
    'NIFTY FINANCIAL SERVICES 25/50': 118, 'NIFTY FMCG': 39, 'NIFTY IT': 19, 'NIFTY MEDIA': 50, 'NIFTY METAL': 51,
    'NIFTY PHARMA': 41, 'NIFTY PSU BANK': 43, 'NIFTY REALTY': 34, 'NIFTY PRIVATE BANK': 79, 'NIFTY HEALTHCARE INDEX': 123,
    'NIFTY CONSUMER DURABLES': 122, 'NIFTY OIL &amp; GAS': 126}

    indices_list = indices_investing.keys()
    if request.method=="GET":
        data_html="this is get"
        print(data_html)

    elif request.method=="POST":
        frontend_data=request.get_data()
        frontend_data1=frontend_data.decode()
        try:
            print("we are in the city")
            # frontend_data=request,get_data()
            print(frontend_data)

            id = indices_investing[frontend_data1]  #'cnx-midcap'
            # url = f'https://www.investing.com/indices/{index}-components'

            url = f'https://www.moneycontrol.com/stocks/marketstats/indexcomp.php?optex=NSE&opttopic=indexcomp&index={id}'
            
            req = re.get(url)  # taking request from url
            content = req.content  # taking content from url
            # print(type(content))
            data = pd.read_html(content)
            dataframe1 = data[0]
            dataframe1['Company Name'] = dataframe1['Company Name'].str.replace('  Add to Watchlist  Add to Portfolio', '')
            # print(type(data))
            # print(type(dataframe1))
            # try:
            #     dataframe1.drop('Unnamed: 0',axis=1,inplace=True)
            # except:
            #     pass

            # try:
            #     dataframe1.drop('Unnamed: 1',axis=1,inplace=True)
            # except:
            #     pass

            # try:
            #     dataframe1.drop('Unnamed: 9',axis=1,inplace=True)
            # except:
            #     pass

            # dataframe1.drop(['Unnamed: 9','Unnamed: 0'], axis=1, inplace=True)
            # # dataframe1.drop('Unnamed: 0', axis=1, inplace=True)
            data_html = dataframe1.to_html()
            print("try is success")
        except Exception as e:
            print("in expection ", e)
            data_html="this is except"

    # return render_template('index.html',data_html2=data_html,indices=indices_list)  # [data_html]
    return [data_html]

app.run()
