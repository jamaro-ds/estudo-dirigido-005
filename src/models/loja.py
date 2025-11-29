# src/models/loja.py
class Loja:
    """
    Representa uma loja que vende equipamentos.
    Atributos:
      - id: identificador no banco (int)
      - nome: nome da loja (str)
      - endereco: endereço (str)
    """
    def __init__(self, id, nome, endereco):
        self.id = id
        self.nome = nome
        self.endereco = endereco

    def __str__(self):
        return f"{self.nome} ({self.endereco})"
