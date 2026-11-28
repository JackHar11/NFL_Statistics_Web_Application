import django_tables2 as tables
from .models import Person

def create_dynamic_table(data):
    """
    Create a django-tables2 Table class dynamically based on the keys in `data`.
    :param data: List of dicts, each dict representing a row.
    :return: Table class instance.
    """
    if not data:
        raise ValueError("Data cannot be empty.")

    # Extract column names from the first row
    column_names = list(data[0].keys())

    # Dynamically create a Table subclass
    attrs = {}
    for col in column_names:
        attrs[col] = tables.Column(verbose_name=col.capitalize())

    # Create the table class dynamically
    DynamicTable = type("DynamicTable", (tables.Table,), attrs)

    return DynamicTable(data)