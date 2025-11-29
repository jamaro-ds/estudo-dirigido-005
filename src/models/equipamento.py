# src/models/equipamento.py
class Equipamento:
    """
    Representa um equipamento cadastrado.
    Atributos:
      - id: identificador no banco (int)
      - loja_id: id da loja (int)
      - nome: nome do equipamento (str)
      - modelo: modelo (str)
      - serial: número serial (str)
      - data_compra: data de compra (datetime.date)
      - preco: preço (Decimal/float)
    """
    def __init__(self, id, loja_id, nome, modelo, serial, data_compra, preco):
        self.id = id
        self.loja_id = loja_id
        self.nome = nome
        self.modelo = modelo
        self.serial = serial
        self.data_compra = data_compra
        self.preco = preco

    def __str__(self):
        return f"{self.nome} ({self.modelo}) - comprado em {self.data_compra}"
