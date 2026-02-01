import json

from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST, require_http_methods
from django.contrib.auth.decorators import login_required

from .models import PlayerProfile, Level, CompletedLevel


# -------------------- PAGE VIEWS --------------------

def login_page(request):
    return render(request, "game/login.html")

@login_required
def dashboard_page(request):
    return render(request, "game/dashboard.html")

@login_required
def level_page(request):
    return render(request, "game/level.html")


@login_required
def profile_page(request):
    """Render the profile page showing username, XP, rank and completed levels."""
    return render(request, "game/profile.html")


# -------------------- AUTH API --------------------

@csrf_exempt
@require_POST
def signup(request):
    data = json.loads(request.body)
    username = data.get("username")
    password = data.get("password")
    # accept case-insensitive language names and default to 'python'
    language = data.get("language", "python")
    if isinstance(language, str):
        language = language.lower()
    if language not in dict(PlayerProfile.LANGUAGE_CHOICES):
        language = 'python'

    if User.objects.filter(username=username).exists():
        return JsonResponse({"success": False, "error": "Username already exists"}, status=400)

    user = User.objects.create_user(username=username, password=password)
    PlayerProfile.objects.create(user=user, selected_language=language)

    login(request, user)
    return JsonResponse({"success": True})


@csrf_exempt
@require_POST
def login_view(request):
    data = json.loads(request.body)
    username = data.get("username")
    password = data.get("password")

    user = authenticate(request, username=username, password=password)

    if user:
        login(request, user)
        return JsonResponse({"success": True})

    return JsonResponse({"success": False, "error": "Invalid credentials"}, status=400)


@csrf_exempt
@login_required
@require_POST
def logout_view(request):
    logout(request)
    return JsonResponse({"success": True})


# -------------------- PROFILE & LEVELS --------------------

@login_required
def profile(request):
    profile, _ = PlayerProfile.objects.get_or_create(
        user=request.user,
        defaults={'selected_language': 'python'}
    )

    # totals for selected language
    levels = Level.objects.filter(language=profile.selected_language)
    total_levels = levels.count()
    completed_qs = CompletedLevel.objects.filter(player=profile, level__language=profile.selected_language)
    completed_count = completed_qs.count()

    # breakdown by difficulty
    def counts_by_difficulty(diff):
        total = levels.filter(difficulty=diff).count()
        completed = completed_qs.filter(level__difficulty=diff).count()
        return {"total": total, "completed": completed}

    beginner = counts_by_difficulty('beginner')
    moderate = counts_by_difficulty('moderate')
    advanced = counts_by_difficulty('advanced')

    percent = int((completed_count / total_levels) * 100) if total_levels else 0

    # xp to next rank helper
    def xp_to_next(cur_xp):
        if cur_xp >= 100:
            return 0, 'Master'
        if cur_xp >= 60:
            return 100 - cur_xp, 'Master'
        if cur_xp >= 30:
            return 60 - cur_xp, 'Adept'
        return 30 - cur_xp, 'Apprentice'

    xp_needed, next_rank = xp_to_next(profile.xp)

    return JsonResponse({
        "username": request.user.username,
        "xp": profile.xp,
        "rank": profile.rank,
        "selected_language": profile.selected_language,
        "total_levels": total_levels,
        "completed_levels": completed_count,
        "completion_percent": percent,
        "by_difficulty": {
            "beginner": beginner,
            "moderate": moderate,
            "advanced": advanced,
        },
        "xp_to_next_rank": xp_needed,
        "next_rank": next_rank,
    })


@login_required
@require_http_methods(["GET", "POST"])
def levels(request):
    profile, _ = PlayerProfile.objects.get_or_create(
        user=request.user,
        defaults={'selected_language': 'python'}
    )

    # Change selected language
    if request.method == "POST":
        data = json.loads(request.body)
        lang = data.get("language")

        if lang in dict(PlayerProfile.LANGUAGE_CHOICES):
            profile.selected_language = lang
            profile.save()
            return JsonResponse({"success": True, "selected_language": profile.selected_language})

        return JsonResponse({"success": False, "error": "Invalid language"}, status=400)

    levels = list(Level.objects.filter(language=profile.selected_language))

    # order by difficulty (beginner -> moderate -> advanced) then number
    order_map = {"beginner": 0, "moderate": 1, "advanced": 2}
    levels.sort(key=lambda l: (order_map.get(l.difficulty, 0), l.number))

    completed = set(
        CompletedLevel.objects.filter(player=profile)
        .values_list("level__number", flat=True)
    )

    data = []
    for lvl in levels:
        data.append({
            "number": lvl.number,
            "title": lvl.title,
            "xp_reward": lvl.xp_reward,
            "difficulty": lvl.difficulty,
            "completed": lvl.number in completed,
        })

    return JsonResponse({"levels": data})


@login_required
def level_detail(request, number):
    profile = PlayerProfile.objects.get(user=request.user)

    level = get_object_or_404(
        Level,
        number=number,
        language=profile.selected_language
    )

    completed = CompletedLevel.objects.filter(
        player=profile,
        level=level
    ).exists()

    return JsonResponse({
        "number": level.number,
        "title": level.title,
        "story": level.story,
        "syntax": level.syntax,
        "example": level.example,
        "hint": level.hint,
        "quiz": level.quiz,
        "xp_reward": level.xp_reward,
        "completed": completed,
    })


# -------------------- CODE SUBMISSION --------------------

@csrf_exempt
@login_required
@require_POST
def submit_code(request):
    data = json.loads(request.body)

    level_number = data.get("level")
    code = data.get("code")

    profile, _ = PlayerProfile.objects.get_or_create(
        user=request.user,
        defaults={'selected_language': 'python'}
    )
    level = get_object_or_404(
        Level,
        number=level_number,
        language=profile.selected_language
    )

    already_completed = CompletedLevel.objects.filter(
        player=profile,
        level=level
    ).exists()

    is_correct = code.strip() == level.correct_answer.strip()

    xp_awarded = 0

    if is_correct and not already_completed:
        profile.xp += level.xp_reward

        # Rank system
        if profile.xp >= 100:
            profile.rank = "Master"
        elif profile.xp >= 60:
            profile.rank = "Adept"
        elif profile.xp >= 30:
            profile.rank = "Apprentice"

        profile.save()
        CompletedLevel.objects.create(player=profile, level=level)
        xp_awarded = level.xp_reward

    return JsonResponse({
        "correct": is_correct,
        "xp": profile.xp,
        "rank": profile.rank,
        "already_completed": already_completed,
        "xp_awarded": xp_awarded,
    })
