"""Set the existing agency account's display name.

Revision ID: 20261230_04
Revises: 20261230_03
"""
from alembic import op

revision = "20261230_04"
down_revision = "20261230_03"
branch_labels = None
depends_on = None


def upgrade():
    op.execute("LOCK TABLE users IN SHARE ROW EXCLUSIVE MODE")
    op.execute("""
        DO $$ BEGIN
          IF EXISTS (SELECT name FROM users WHERE name IN ('+MundoTravel', 'Ariadna') GROUP BY name HAVING count(*) > 1) THEN
            RAISE EXCEPTION 'Hay nombres de cuenta repetidos; revise antes de cambiar';
          END IF;
        END $$
    """)
    op.execute("UPDATE users SET name = 'Ariadna Elizondo' WHERE name IN ('+MundoTravel', 'Ariadna')")


def downgrade():
    raise RuntimeError("El nombre original no se puede identificar automaticamente; restaura un respaldo.")
