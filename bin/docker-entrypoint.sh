#!/bin/bash
set -e

# Run database migrations
echo "Running database migrations..."
alembic upgrade head

echo "Migrations complete. Starting application..."
exec "$@"
