# Dado un conjunto de correos enviados y otros de correos entregados, muestra los correos que no fueron entregados.

correos_enviados = {"juan@mail.com", "ana@mail.com", "luis@mail.com", "maria@mail.com"}
correos_entregados = {"ana@mail.com", "maria@mail.com"}

correos_no_entregados = correos_enviados - correos_entregados

print("Correos enviados:", correos_enviados)
print("Correos entregados:", correos_entregados)
print("Correos NO entregados:", correos_no_entregados)
