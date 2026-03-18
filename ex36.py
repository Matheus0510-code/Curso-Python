casavalor=float(input('Qual o valor da casa? '))
salario=float(input('Qual é o seu salário?'))
anos=int(input('Em quantos anos deseja pagar?'))
quantidadepar=anos * 12
valorpar=casavalor / quantidadepar
porcentagem=(salario*30) / 100
if porcentagem >= valorpar:
    print('O empréstimo foi aprovado!')
    print('O valor total é de R${:.2f}'.format(casavalor))
    print('Você irá pagar {} parcelas de R${:.2f}'.format(quantidadepar, valorpar))
else:
    print('Para pagar uma casa de R${:.2f} em {} anos, o valor da parcela será de {:.2f}'.format(casavalor, anos, valorpar))
    print('O emprestimo foi recusado!')