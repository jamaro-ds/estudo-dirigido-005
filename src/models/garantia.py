# src/models/garantia.py
class Garantia:
    """
    Representa a garantia de um equipamento.
    Atributos:
      - id: identificador (int)
      - equipamento_id: id do equipamento (int)
      - data_inicio: data de início da garantia (datetime.date)
      - data_fim: data de fim da garantia (datetime.date)
      - documento_path: caminho do documento (str)
    """
    def __init__(self, id, equipamento_id, data_inicio, data_fim, documento_path):
        self.id = id
        self.equipamento_id = equipamento_id
        self.data_inicio = data_inicio
        self.data_fim = data_fim
        self.documento_path = documento_path

    def __str__(self):
        return f"Gar. {self.data_inicio} -> {self.data_fim} (equip_id={self.equipamento_id})"
