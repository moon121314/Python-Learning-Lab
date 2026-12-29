from django.core.management import call_command
from django.db.models import ProtectedError
from django.test import TestCase

from .management.commands.orm_examples import forward, reverse
from .models import Department, Employee


class PracticeTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_employees")
        call_command("seed_employees")

    def test_seed_and_protection(self):
        self.assertEqual(Department.objects.count(), 2)
        self.assertCountEqual(
            Employee.objects.values_list("name", "salary", "department__name"),
            [("Sohel", 45000, "Engineering"), ("Rahim", 35000, "Finance")],
        )
        # This runs only against Django's isolated test database.
        with self.assertRaises(ProtectedError):
            Department.objects.get(name="Finance").delete()

    def test_queries(self):
        with self.assertNumQueries(3):
            employees = forward(Employee.objects.all())
        with self.assertNumQueries(1):
            self.assertCountEqual(forward(Employee.objects.select_related("department")), employees)
        with self.assertNumQueries(3):
            teams = reverse(Department.objects.all())
        with self.assertNumQueries(2):
            self.assertCountEqual(reverse(Department.objects.prefetch_related("employees")), teams)
