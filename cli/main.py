import sys
import os


sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.data_fetcher import buscar_dados
from core.valuation import calcular_graham, calcular_bazin, calcular_dcf

def executar_terminal():
    print("\n" + "="*45)
    print("===(Terminal Financeiro)===")
    print("="*45)
    
    while True:
        ticker = input("\nDigite o Ticker (ex: BBAS3) ou 'SAIR': ").upper().strip()
        
        if ticker == 'SAIR':
            print("Encerrando o sistema. Até a próxima!")
            break
        
        if not ticker:
            continue

        print(f"Buscando dados de {ticker} no Yahoo Finance...")
        dados = buscar_dados(ticker)
        
        if "erro" in dados:
            print(f"Falha de conexão: {dados['erro']}")
            continue
            
        if dados["preco"] == 0:
            print(f"Ação '{ticker}' não encontrada ou sem liquidez.")
            continue

        dividendos_reais = dados["dividendo_dinheiro"]
        dy_real_porcentagem = (dividendos_reais / dados["preco"]*100 if dados["preco"] > 0 else 0 )
        
        preco_graham = calcular_graham(dados["lpa"], dados["vpa"])
        preco_teto_bazin = calcular_bazin(dividendos_reais)
        valor_dcf = calcular_dcf(dados["lpa"])

    
        print("\n" + "-"*40)
        print(f" RELATÓRIO DE VALUATION: {dados['ticker']}")
        print("-"*40)
        print(f"Preço de Tela:    R$ {dados['preco']:.2f}")
        print(f"Dividend Yield:   {dy_real_porcentagem:.2f}% (R$ {dividendos_reais:.2f}/ano)")
        print(f"LPA: R$ {dados['lpa']:.2f} | VPA: R$ {dados['vpa']:.2f}")
        print("-"*40)
        print(f"VALOR GRAHAM:      R$ {preco_graham:.2f}")
        print(f"PREÇO TETO BAZIN:  R$ {preco_teto_bazin:.2f}")
        print(f"VALOR DCF (Simp.): R$ {valor_dcf:.2f}")
        print("-"*40)
        
        if dados["preco"] < preco_graham and dados["preco"] < preco_teto_bazin:
            print(" VEREDITO: Ação com desconto agressivo (Graham e Bazin).")
        elif dados["preco"] > preco_graham and dados["preco"] > preco_teto_bazin:
            print(" VEREDITO: Ação cara frente aos tetos de segurança.")
        else:
            print("VEREDITO: Resultados mistos. Avalie seu foco (Renda vs Valor).")

if __name__ == "__main__":
    executar_terminal()