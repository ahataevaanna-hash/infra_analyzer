"""add description to territories

Revision ID: 002
Revises: 001
Create Date: 2026-06-11
"""

from alembic import op
import sqlalchemy as sa

revision = '002'
down_revision = '001'   # ← Убедитесь, что 001 – это ID первой миграции. Если у первой миграции revision другое, укажите его.
branch_labels = None
depends_on = None

def upgrade():
    op.add_column("territories", sa.Column("description", sa.String(500), nullable=True))

def downgrade():
    op.drop_column("territories", "description")