"""Shorten existing folios while preserving their sequence numbers.

Revision ID: 20261230_03
Revises: 20261017_02
"""
from alembic import op

revision = "20261230_03"
down_revision = "20261017_02"
branch_labels = None
depends_on = None


def upgrade():
    # Run with application writes stopped: nextval() itself is not blocked by this lock.
    op.execute("LOCK TABLE quotes IN ACCESS EXCLUSIVE MODE")
    op.execute("""
        DO $$ BEGIN
          IF EXISTS (SELECT 1 FROM quotes WHERE folio !~ '^(MT-[0-9]{4}-[0-9]+|[0-9]+)$') THEN
            RAISE EXCEPTION 'Formato de folio no reconocido; revisar antes de migrar';
          END IF;
        END $$
    """)
    op.execute("""
        CREATE TEMP TABLE folio_renumber ON COMMIT DROP AS
        SELECT id, folio AS previous_folio, substring(folio FROM '[0-9]+$')::bigint AS n
        FROM quotes
    """)
    op.execute("""
        DO $$ BEGIN
          IF EXISTS (SELECT n FROM folio_renumber GROUP BY n HAVING count(*) > 1) THEN
            RAISE EXCEPTION 'Folios duplicados al abreviar; revisar antes de migrar';
          END IF;
        END $$
    """)
    op.execute("CREATE TABLE quote_folio_migration_20261230 AS SELECT id AS quote_id, previous_folio, n FROM folio_renumber")
    op.execute("UPDATE quotes SET folio = 'temp-' || quotes.id::text")
    op.execute("UPDATE quotes SET folio = lpad(f.n::text, greatest(3, length(f.n::text)), '0') FROM folio_renumber f WHERE quotes.id = f.id")
    # Do not rewind a sequence that has already handed out larger values.
    op.execute("""
        SELECT setval('quote_folio_seq', greatest((SELECT last_value FROM quote_folio_seq), max(n)), true)
        FROM folio_renumber HAVING count(*) > 0
    """)


def downgrade():
    raise RuntimeError("La migracion no se revierte automaticamente; restaura un respaldo.")
