estoque = ["monitor", "teclado", "mouse", "headset"]
print (estoque)
estoque.append("webcam")
print (estoque)
estoque[1]= "teclado mecanico"
print (estoque)
print (f"Impressora esta no estoque? {'impressora' in estoque}")
estoque.remove("mouse")
print (estoque)