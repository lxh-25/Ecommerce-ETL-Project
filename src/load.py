from sqlalchemy import create_engine

def load_data(chunk, db_url, table_name):
    engine = create_engine(db_url)
    chunk.to_sql(table_name, con=engine, if_exists='append', index=False)