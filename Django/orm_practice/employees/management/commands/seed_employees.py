from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from employees.models import Department, Employee


class Command(BaseCommand):
    help = "Add missing SQLite examples without overwriting existing employees."

    @transaction.atomic
    def handle(self, **options):
        for name, salary, team in [
            ("Sohel", 45000, "Engineering"),
            ("Rahim", 35000, "Finance"),
        ]:
            department, _ = Department.objects.get_or_create(name=team)
            try:
                employee, created = Employee.objects.get_or_create(
                    name=name, defaults={"salary": salary, "department": department}
                )
            except Employee.MultipleObjectsReturned:
                raise CommandError(f"Multiple employees named {name}. Check data first.")
            if employee.salary != salary or employee.department_id != department.pk:
                raise CommandError(f"Conflicting data for {name}. Seed rolled back.")
            self.stdout.write(f"{name}: {'created' if created else 'already present'}")
