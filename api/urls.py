"""
urls.py — маршруты (URL-паттерны) для приложения api.

Здесь мы связываем URL-адреса с классами-обработчиками из views.py.

Все маршруты начинаются с /api/ (это задаётся в главном urls.py проекта).
"""

from django.urls import path
from . import views

# urlpatterns — список маршрутов
urlpatterns = [
    # ─── Создание голосования ─────────────────────────────────────────────
    # POST /api/elections/
    path(
        "elections/",
        views.ElectionListView.as_view(),
        name="election-list"
    ),

    # ─── Данные о голосовании ─────────────────────────────────────────────
    # GET /api/elections/<id>/
    path(
        "elections/<int:election_id>/",
        views.ElectionDetailView.as_view(),
        name="election-detail"
    ),

    # ─── Добавление в белый список ────────────────────────────────────────
    # POST /api/elections/<id>/whitelist/
    path(
        "elections/<int:election_id>/whitelist/",
        views.WhitelistView.as_view(),
        name="election-whitelist"
    ),

    # ─── Закрытие голосования ─────────────────────────────────────────────
    # POST /api/elections/<id>/close/
    path(
        "elections/<int:election_id>/close/",
        views.CloseElectionView.as_view(),
        name="election-close"
    ),

    # ─── Результаты голосования ───────────────────────────────────────────
    # GET /api/elections/<id>/results/
    path(
        "elections/<int:election_id>/results/",
        views.ElectionResultsView.as_view(),
        name="election-results"
    ),

    # ─── Статус избирателя ────────────────────────────────────────────────
    # GET /api/elections/<id>/voters/<address>/status/
    path(
        "elections/<int:election_id>/voters/<str:address>/status/",
        views.VoterStatusView.as_view(),
        name="voter-status"
    ),
]
