from django.core.management.base import BaseCommand
from onlinecourse.models import Course, Lesson, Exam, Question, Choice


class Command(BaseCommand):
    help = "Create demo course, lessons, and a mock exam."

    def handle(self, *args, **options):
        course, _ = Course.objects.get_or_create(
            name="Introduction to Cybersecurity",
            defaults={"description": "Learn the foundations of cybersecurity."},
        )
        Lesson.objects.get_or_create(
            course=course, title="Security Fundamentals",
            defaults={"content": "CIA triad, threats, and basic controls.", "order": 1},
        )
        Lesson.objects.get_or_create(
            course=course, title="Network Security",
            defaults={"content": "Understand firewalls and secure communication.", "order": 2},
        )
        exam, _ = Exam.objects.get_or_create(
            course=course, title="Cybersecurity Mock Exam",
            defaults={"description": "A short practice assessment.", "passing_score": 60},
        )
        question, _ = Question.objects.get_or_create(
            exam=exam, question_text="What does CIA stand for in information security?",
            defaults={"order": 1},
        )
        Choice.objects.get_or_create(
            question=question, choice_text="Confidentiality, Integrity, Availability",
            defaults={"is_correct": True},
        )
        Choice.objects.get_or_create(
            question=question, choice_text="Central Intelligence Agency",
            defaults={"is_correct": False},
        )
        question2, _ = Question.objects.get_or_create(
            exam=exam, question_text="Which tool filters network traffic?",
            defaults={"order": 2},
        )
        Choice.objects.get_or_create(
            question=question2, choice_text="Firewall",
            defaults={"is_correct": True},
        )
        Choice.objects.get_or_create(
            question=question2, choice_text="Text editor",
            defaults={"is_correct": False},
        )
        self.stdout.write(self.style.SUCCESS("Demo course and exam created."))
