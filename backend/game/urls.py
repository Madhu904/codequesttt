from django.urls import path
from . import views

urlpatterns = [
    # ---------------- PAGES ----------------
    path("", views.login_page, name="login_page"),
    path("dashboard/", views.dashboard_page, name="dashboard_page"),
    path("level/", views.level_page, name="level_page"),
    path("profile_page/", views.profile_page, name="profile_page"),

    # ---------------- API ----------------
    path("signup/", views.signup, name="signup"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),

    path("profile/", views.profile, name="profile"),
    path("levels/", views.levels, name="levels"),
    path("level/<int:number>/", views.level_detail, name="level_detail"),
    path("submit/", views.submit_code, name="submit_code"),
]
