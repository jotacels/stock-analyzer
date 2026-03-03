import yfinance as yf
import pandas as pd


def buscar_dados(ticker):
    ticker_formatado = f"{ticker}.SA"

    try:
        acao = yf.Ticker(ticker_formatado)
        info = acao.info
        historico_div = acao.dividends
        dividendos_12m = 0.0

        if not historico_div.empty:
            fuso_horario = historico_div.index.tz
            data_corte = pd.Timestamp.now(tz=fuso_horario) - pd.Timedelta(days=365)
            dividendos_12m = historico_div[historico_div.index >= data_corte].sum()

        return {
            "ticker": ticker.upper(),
            "preco": float(info.get("currentPrice") or 0.0),
            "pl": float(info.get("trailingPE") or 0.0),
            "pvp": float(info.get("priceToBook") or 0.0),
            "roe": float(info.get("returnOnEquity") or 0.0),
            "dividendo_dinheiro": float(dividendos_12m),
            "lpa": float(info.get("trailingEps") or 0.0),
            "vpa": float(info.get("bookValue") or 0.0)
        }

    except Exception as e:
        return {"erro": str(e)}