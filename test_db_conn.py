from sqlalchemy import text
from db import engine

print('Connecting to DB...')
with engine.connect() as conn:
    print('DB version:', conn.execute(text('select version()')).scalar())
    print('Current DB:', conn.execute(text('select current_database()')).scalar())
    print('User:', conn.execute(text('select current_user')).scalar())
print('Connection OK')