import json

from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.http import JsonResponse
from django.shortcuts import redirect, render
from django.views.decorators.http import require_http_methods

from .models import Course, UserSchedule


@login_required
def course_planner(request):
    all_courses = Course.objects.all().order_by("id")
    return render(request, "index.html", {"courses": all_courses})


def register_view(request):
    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = UserCreationForm()

    return render(request, "register.html", {"form": form})


@require_http_methods(["GET", "POST"])
def schedule_api(request):
    if not request.user.is_authenticated:
        return JsonResponse({"error": "請先登入"}, status=401)

    if request.method == "GET":
        record = UserSchedule.objects.filter(user=request.user).first()
        return JsonResponse({
            "schedule": (
                record.schedule
                if record and isinstance(record.schedule, dict)
                else {}
            ),
            "updated_at": record.updated_at.isoformat() if record else None,
        })

    if len(request.body) > 50_000:
        return JsonResponse({"error": "資料過大"}, status=400)

    try:
        payload = json.loads(request.body.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return JsonResponse({"error": "資料格式錯誤"}, status=400)

    if not isinstance(payload, dict):
        return JsonResponse({"error": "資料格式錯誤"}, status=400)

    raw_schedule = payload.get("schedule")
    if not isinstance(raw_schedule, dict):
        return JsonResponse({"error": "schedule 必須為物件"}, status=400)

    valid_course_ids = {
        str(cid) for cid in Course.objects.values_list("id", flat=True)
    }

    cleaned = {}
    for course_id, pos in raw_schedule.items():
        cid = str(course_id)
        if cid not in valid_course_ids or not isinstance(pos, dict):
            continue

        day = pos.get("day")
        period = pos.get("period")
        if (
            isinstance(day, int)
            and not isinstance(day, bool)
            and isinstance(period, int)
            and not isinstance(period, bool)
            and 1 <= day <= 5
            and 1 <= period <= 9
        ):
            cleaned[cid] = {"day": day, "period": period}

    record, _ = UserSchedule.objects.update_or_create(
        user=request.user,
        defaults={"schedule": cleaned},
    )

    return JsonResponse({
        "ok": True,
        "schedule": record.schedule,
        "updated_at": record.updated_at.isoformat(),
    })