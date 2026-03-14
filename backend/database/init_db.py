from database.session import engine
from database.models import Base
import database.models


def init_db():
    print("Iniciando crianção de tabelas...")
    Base.metadata.create_all(bind=engine)
    print("Tabelas criadas com sucesso!")

if __name__ == "__main__":
    init_db()