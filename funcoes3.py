#Questao 3
def soma_imposto(taxa, custo):
  valor_imposto = custo * (taxa / 100)
  preco_final = custo + valor_imposto
  return preco_final