from django.core.management.base import BaseCommand
from django.db import connection
from django.test.utils import CaptureQueriesContext

from employees.models import Department, Employee


def forward(rows):
    return [(e.name, e.department.name if e.department_id else None) for e in rows]


def reverse(rows):
    return [(d.name, [e.name for e in d.employees.all()]) for d in rows]


class Command(BaseCommand):
    help = "Compare lazy relationship access with eager loading after seed_employees."

    def handle(self, **options):
        employees = Employee.objects.all().filter(name__in=["Sohel", "Rahim"])
        departments = Department.objects.filter(name__in=["Engineering", "Finance"])
        self.stdout.write(str(employees.get(name="Sohel")))
        self.stdout.write(f"Outside Finance: {employees.exclude(department__name='Finance').count()}")

        # Fresh querysets prevent result caching from hiding the N+1 queries.
        for label, read, rows in [
            ("Forward", forward, employees.all()),
            ("select_related", forward, employees.select_related("department")),
            ("Reverse", reverse, departments.all()),
            ("prefetch_related", reverse, departments.prefetch_related("employees")),
        ]:
            with CaptureQueriesContext(connection) as queries:
                result = read(rows)
            self.stdout.write(f"{label}: {len(queries)} queries, {result}")
            for query in queries:
                self.stdout.write(query["sql"])
