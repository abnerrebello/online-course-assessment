from django.contrib.auth.decorators import login_required
from django.http import HttpResponseBadRequest, HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from django.urls import reverse

from .models import Choice, Course, Enrollment, Submission


def course_list(request):
    courses = Course.objects.all()
    return render(request, "onlinecourse/course_list.html", {"courses": courses})


def course_details(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    return render(
        request,
        "onlinecourse/course_details_bootstrap.html",
        {"course": course}
    )


@login_required
def submit(request, course_id):
    if request.method != "POST":
        return HttpResponseBadRequest("Exam submissions must use POST.")

    course = get_object_or_404(Course, pk=course_id)

    enrollment = get_object_or_404(
        Enrollment,
        user=request.user,
        course=course
    )

    submitted_answers = extract_answers(request, course)

    submission = Submission.objects.create(enrollment=enrollment)
    submission.choices.set(submitted_answers)

    return HttpResponseRedirect(
        reverse(
            "onlinecourse:show_exam_result",
            args=(course.id, submission.id)
        )
    )


def extract_answers(request, course=None):
    choice_ids = []

    for key, values in request.POST.lists():
        if key.startswith("choice"):
            for value in values:
                if value.isdigit():
                    choice_ids.append(int(value))

    queryset = Choice.objects.filter(pk__in=choice_ids)

    if course is not None:
        queryset = queryset.filter(question__course=course)

    return list(queryset)


@login_required
def show_exam_result(request, course_id, submission_id):
    course = get_object_or_404(Course, pk=course_id)

    submission = get_object_or_404(
        Submission,
        pk=submission_id,
        enrollment__user=request.user,
        enrollment__course=course
    )

    submitted_choices = list(
        submission.choices.select_related("question")
    )

    submitted_ids = {choice.id for choice in submitted_choices}
    questions = list(course.question_set.prefetch_related("choice_set"))

    total_points = sum(question.grade for question in questions)
    achieved_points = 0
    question_results = []

    for question in questions:
        selected_for_question = [
            choice for choice in submitted_choices
            if choice.question_id == question.id
        ]

        is_correct = question.is_get_score(selected_for_question)

        if is_correct:
            achieved_points += question.grade

        choices = []

        for choice in question.choice_set.all():
            choices.append({
                "choice": choice,
                "selected": choice.id in submitted_ids,
                "is_correct": choice.is_correct
            })

        question_results.append({
            "question": question,
            "is_correct": is_correct,
            "choices": choices
        })

    grade = (
        round((achieved_points / total_points) * 100)
        if total_points else 0
    )

    context = {
        "course": course,
        "submission": submission,
        "submitted_choices": submitted_choices,
        "question_results": question_results,
        "achieved_points": achieved_points,
        "total_points": total_points,
        "grade": grade,
        "passed": grade >= 80
    }

    return render(
        request,
        "onlinecourse/exam_result_bootstrap.html",
        context
    )
