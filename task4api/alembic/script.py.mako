# alembic/script.py.mako
"""${message}

Revision ID: ${up_revision}
Revises: ${down_revision}
Create Date: ${create_date}

"""
from alembic import op
import sqlalchemy as sa
# import your custom types here if any (e.g., from app.models import MyEnum)

# revision identifiers, used by Alembic.
revision = '${up_revision}' # <--- هذا السطر هو مفتاح الحل
down_revision = '${down_revision}'
branch_labels = ${branch_labels or 'None'}
depends_on = ${depends_on or 'None'}


def upgrade():
    ${upgrades if upgrades else "pass"}


def downgrade():
    ${downgrades if downgrades else "pass"}