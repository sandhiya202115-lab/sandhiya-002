from django.test import TestCase
from datetime import date, timedelta
from .scoring import calculate_score, detect_cycle

class ScoringTests(TestCase):

    def test_score_increases_with_importance(self):
        t1 = {"title": "A", "due_date": date.today(), "estimated_hours": 2, "importance": 1, "dependencies": []}
        t2 = {"title": "B", "due_date": date.today(), "estimated_hours": 2, "importance": 10, "dependencies": []}
        s1, _ = calculate_score(t1, [t1, t2])
        s2, _ = calculate_score(t2, [t1, t2])
        self.assertTrue(s2 > s1)

    def test_urgency_scoring(self):
        task = {"title": "X", "due_date": date.today() - timedelta(days=1),
                "estimated_hours": 2, "importance": 5, "dependencies": []}
        score, _ = calculate_score(task, [task])
        self.assertTrue(score > 5)

    def test_cycle_detection(self):
        tasks = {
            "A": {"dependencies": ["B"]},
            "B": {"dependencies": ["A"]},
        }
        self.assertTrue(detect_cycle(tasks))
