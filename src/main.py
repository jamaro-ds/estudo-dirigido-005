# src/main.py
from database import Database
from models.equipamento import Equipamento
from models.garantia import Garantia
from models.loja import Loja
from datetime import date
import os

def format_row(row):
    # Recebe dict do RealDictCursor e retorna string legível
    return " | ".join(f"{k}: {v}" for k, v in row.items())

def main():
    # Config via env variables ou valores padrão
    db = Database(
        dbname=os.getenv("PG_DB", "app_garantia"),
        user=os.getenv("PG_USER", "postgres"),
        password=os.getenv("PG_PASS", "senha"),
        host=os.getenv("PG_HOST", "localhost"),
        port=os.getenv("PG_PORT", "5432")
    )

    try:
        # Consulta 1: equipamentos vinculados a cada loja
        q1 = """
        SELECT l.id as loja_id, l.nome as loja, e.id as equipamento_id, e.nome as equipamento, e.serial
        FROM loja l
        LEFT JOIN equipamento e ON e.loja_id = l.id
        ORDER BY l.id;
        """
        equipamentos_por_loja = db.query(q1)
        print("\n> Equipamentos por loja:")
        for r in equipamentos_por_loja:
            print(format_row(r))

        # Consulta 2: garantias vencendo nos próximos 30 dias
        q2 = """
        SELECT g.id, g.equipamento_id, g.data_fim, e.nome as equipamento, l.nome as loja
        FROM garantia g
        JOIN equipamento e ON e.id = g.equipamento_id
        JOIN loja l ON l.id = e.loja_id
        WHERE g.data_fim BETWEEN CURRENT_DATE AND CURRENT_DATE + INTERVAL '30 days'
        ORDER BY g.data_fim;
        """
        proximas = db.query(q2)
        print("\n> Garantias vencendo nos próximos 30 dias:")
        for r in proximas:
            print(format_row(r))

        # Consulta 3: loja com maior número de garantias vencidas
        q3 = """
        SELECT l.id as loja_id, l.nome as loja, COUNT(*) as garantias_vencidas
        FROM garantia g
        JOIN equipamento e ON e.id = g.equipamento_id
        JOIN loja l ON l.id = e.loja_id
        WHERE g.data_fim < CURRENT_DATE
        GROUP BY l.id, l.nome
        ORDER BY garantias_vencidas DESC
        LIMIT 1;
        """
        maior = db.query(q3)
        print("\n> Loja com maior número de garantias vencidas:")
        for r in maior:
            print(format_row(r))
        if not maior:
            print("Nenhuma garantia vencida encontrada.")

        # Consulta 4: tempo médio de garantia por loja (em dias)
        q4 = """
        SELECT l.id as loja_id, l.nome as loja,
               AVG((g.data_fim - g.data_inicio))::numeric(10,2) as media_dias_garantia
        FROM garantia g
        JOIN equipamento e ON e.id = g.equipamento_id
        JOIN loja l ON l.id = e.loja_id
        GROUP BY l.id, l.nome
        ORDER BY l.id;
        """
        medias = db.query(q4)
        print("\n> Tempo médio de garantia por loja (dias):")
        for r in medias:
            print(format_row(r))

    finally:
        db.close()

if __name__ == "__main__":
    main()
