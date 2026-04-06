from flask import Flask, jsonify
from flask_cors import CORS
import yfinance as yf

app = Flask(__name__)
CORS(app)

@app.route('/prices')
def prices():
    tickers = ['BIL','JPST','UNH','QQQ','ES3.SI','JNJ','COST',
               'D05.SI','MSFT','NVDA','META','GOOGL','AMZN','XLF',
               'VOO','AXP','XLK','LMT','BAC','ITA','AAPL']
    result = {}
    try:
        data = yf.download(' '.join(tickers), period='7d', interval='1d',
                           group_by='ticker', auto_adjust=True, progress=False)
        for t in tickers:
            try:
                df = data[t]
                closes = df['Close'].dropna().tolist()
                info = yf.Ticker(t).fast_info
                result[t] = {
                    'price': round(float(info.last_price), 4),
                    'prev':  round(float(closes[-2]) if len(closes)>1 else float(closes[-1]), 4),
                    'week':  [round(float(x),4) for x in closes],
                    'hi52':  round(float(info.year_high), 4),
                    'lo52':  round(float(info.year_low), 4),
                }
            except:
                result[t] = None
    except:
        pass
    return jsonify(result)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
