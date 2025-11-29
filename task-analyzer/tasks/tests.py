from django.test import TestCase, Client
from datetime import date, timedelta

from .scoring import calculate_task_score


class TaskScoringTests(TestCase):

    def test_overdue_task_priority(self):
        task = {
            "title": "Overdue task",
            "due_date": (date.today() - timedelta(days=5)).strftime("%Y-%m-%d"),
            "importance": 5,
            "estimated_hours": 1
        }

        score = calculate_task_score(task)

        # Overdue tasks should have high priority
        self.assertTrue(score >= 100)


    def test_high_importance_task(self):
        task = {
            "title": "Important task",
            "due_date": (date.today() + timedelta(days=10)).strftime("%Y-%m-%d"),
            "importance": 10,
            "estimated_hours": 2
        }

        score = calculate_task_score(task)

        self.assertTrue(score >= 50)


    def test_quick_task_bonus(self):
        task = {
            "title": "Quick task",
            "due_date": (date.today() + timedelta(days=5)).strftime("%Y-%m-%d"),
            "importance": 3,
            "estimated_hours": 1
        }

        score = calculate_task_score(task)

        self.assertTrue(score > 15)


class APITestCases(TestCase):

    def setUp(self):
        self.client = Client()

    def test_analyze_endpoint(self):

        tasks = [
            {
                "title": "Task 1",
                "due_date": (date.today() + timedelta(days=1)).strftime("%Y-%m-%d"),
                "importance": 9,
                "estimated_hours": 1
            },
            {
                "title": "Task 2",
                "due_date": (date.today() + timedelta(days=10)).strftime("%Y-%m-%d"),
                "importance": 3,
                "estimated_hours": 4
            }
        ]

        response = self.client.post(
            "/api/tasks/analyze/",
            data={"tasks": tasks},
            content_type="application/json"
        )

        self.assertEqual(response.status_code, 200)
        self.assertIn("tasks", response.json())


    def test_suggest_endpoint(self):

        response = self.client.get("/api/tasks/suggest/")

        self.assertEqual(response.status_code, 200)
        self.assertIn("top_tasks", response.json())