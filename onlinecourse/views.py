from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from .models import Course, Exam, Submission


def course_list(request):
    courses = Course.objects.all()
    return render(request, "onlinecourse/course_list.html", {"courses": courses})


def course_details(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    return render(request, "onlinecourse/course_details_bootstrap.html", {"course": course})


@login_required
def submit(request, exam_id):
    exam = get_object_or_404(Exam, pk=exam_id)
    if request.method != "POST":
        return redirect("onlinecourse:course_details", course_id=exam.course_id)

    questions = exam.questions.prefetch_related("choices").all()
    correct = 0
    total = questions.count()

    for question in questions:
        selected_id = request.POST.get(f"question_{question.id}")
        if selected_id and question.choices.filter(pk=selected_id, is_correct=True).exists():
            correct += 1

    score = round((correct / total) * 100) if total else 0
    submission = Submission.objects.create(
        exam=exam,
        student=request.user,
        score=score,
        total_questions=total,
        passed=score >= exam.passing_score,
    )
    return redirect("onlinecourse:show_exam_result", submission_id=submission.id)


@login_required
def show_exam_result(request, submission_id):
    submission = get_object_or_404(
        Submission.objects.select_related("exam", "student"),
        pk=submission_id,
        student=request.user,
    )
    return render(
        request,
        "onlinecourse/exam_result.html",
        {"submission": submission},
    )
