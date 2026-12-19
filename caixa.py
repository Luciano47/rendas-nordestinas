class Caixa:
 def __init__(self): self.saldo=0; self.mov=[]
 def entrada(self,v,d="venda"): self.saldo+=v; self.mov.append((d,v)); return self.saldo
 def saida(self,v,d="custo"): self.saldo-=v; self.mov.append((d,-v)); return self.saldo
