from sqlalchemy import text

from db import init_engine, get_engine
from db_config import SQLALCHEMY_URL

init_engine(SQLALCHEMY_URL)

with get_engine().begin() as conn:
    conn.execute(
        text("""
            UPDATE users
            SET role_id = 2
            WHERE email = 'victoria.curtis@gxo.com'
        """)
    )

print("Victoria is now an Agent")