from sqlalchemy import create_engine
from sqlalchemy import text


def create_db_connection():

    try:

        engine = create_engine(
            "mysql+pymysql://root:root123@localhost:3306/retail_db"
        )

        # Test connection
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))

        print("Database connected successfully.")

        return engine

    except Exception as e:

        print("Database connection failed.")
        print(e)

        raise