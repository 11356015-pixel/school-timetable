#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys
import secrets

def main():
    """Run administrative tasks."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
    if (
        "RENDER" not in os.environ
        and not os.environ.get("RENDER_EXTERNAL_HOSTNAME")
        and not os.environ.get("DATABASE_URL")
        and "SECRET_KEY" not in os.environ
    ):
        os.environ["SECRET_KEY"] = secrets.token_urlsafe(64)
    
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
