import pandas as pd;
import win32com.client as win32;

tabela = pd.read_excel('Vendas.xlsx')
pd.set_option('display.max_columns', None) #Exibe todas as colunas da tabela

# faturamento por loja
faturamento = tabela[['ID Loja', 'Valor Final']].groupby('ID Loja').sum()


#quantidade de produtos vendidos por loja
quantidade = tabela[['ID Loja', 'Quantidade']].groupby('ID Loja').sum()


#ticket médio por produto (faturamento / quantidade)
ticket_medio = (faturamento['Valor Final']/quantidade['Quantidade']).to_frame()
ticket_medio = ticket_medio.rename(columns={0 : 'Ticket Médio'})

#enviar email
outlook = win32.Dispatch('outlook.application')
mail = outlook.CreateItem(0)
mail.To = 'teste@gmail.com'
mail.Subject = 'Relatório de Vendas por Loja'
mail.HTMLBody = f'''
<p>Prezados,</p>

<p>Segue o relatório de vendas por cada loja.</p>

<p>Faturamento:</p>
{faturamento.to_html(formatters={'Valor Final': 'R${:,.2f}'.format})}

<p>Quantidade vendida:</p>
{quantidade.to_html()}

<p>Ticket médio dos produtos em cada loja:</p>
{ticket_medio.to_html(formatters={'Ticket Médio': 'R${:,.2f}'.format})}

<p>Qualquer dúvida, estou à disposição</p>

<p>Att.,</p>
<p>nome</p>
'''
mail.Send()
print("email enviado")
