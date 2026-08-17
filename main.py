import humanize
import rich
from rich.console import Console
from rich.table import Table
from faker import Faker

from datetime import datetime, timedelta

from application.salary import calculate_salary
from application.db.people import get_employees

if __name__ == '__main__':

    calculate_salary()
    get_employees()

    print(f'Текущая дата - { datetime.strftime( datetime.now().date(), '%d.%m.%Y') }')
    print(f'Текущая дата - { datetime.now().date().strftime('%d.%m.%Y') }')

    # humanize
    print(humanize.intcomma(1234567))
    print(humanize.intword(1234567))
    print(humanize.naturaldelta(timedelta(seconds=1001)))

    # rich
    rich.print("[red bold]Ошибка![/red bold]")
    rich.print("[green]Все хорошо![/green]")

    table = Table(title="Football")
    table.add_column("Club")
    table.add_column("Country")

    table.add_row("Inter", "Italy")
    table.add_row("Barselona", "Spain")

    Console().print(table)

    # Faler
    fake = Faker()

    print(fake.name())
    print(fake.email())
    print(fake.address())