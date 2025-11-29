# src/database.py
import os
import psycopg2
from psycopg2.extras import RealDictCursor

class Database:
    """
    Classe simples para encapsular conexão e consultas.
    Outras funções poderiam ser adicionadas (insert/update/delete).
    """
    def __init__(self, dbname=None, user=None, password=None, host=None, port=None):
        # Lê variáveis de ambiente se parâmetros não forem passados
        self.dbname = dbname or os.getenv("PG_DB", "app_garantia")
        self.user = user or os.getenv("PG_USER", "postgres")
        self.password = password or os.getenv("PG_PASS", "senha")
        self.host = host or os.getenv("PG_HOST", "localhost")
        self.port = port or os.getenv("PG_PORT", "5432")
        self.conn = None

    def connect(self):
        if self.conn is None:
            try:
                self.conn = psycopg2.connect(
                    dbname=self.dbname,
                    user=self.user,
                    password=self.password,
                    host=self.host,
                    port=self.port
                )
            except Exception as e:
                print("Erro conectando ao banco:", e)
                raise

    def query(self, sql, params=None, fetch=True):
        """
        Executa uma consulta SQL. Se fetch=True retorna fetchall() (lista de dicts).
        """
        self.connect()
        cur = self.conn.cursor(cursor_factory=RealDictCursor)
        try:
            cur.execute(sql, params)
            if fetch:
                return cur.fetchall()
            else:
                self.conn.commit()
                return None
        except Exception as e:
            print("Erro na query:", e)
            self.conn.rollback()
            raise
        finally:
            cur.close()

    def close(self):
        if self.conn:
            self.conn.close()
            self.conn = None
