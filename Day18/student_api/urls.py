from django.urls import include, path
from rest_framework.routers import DefaultRouter
from students.views import StudentViewSet

router = DefaultRouter()
router.register("students", StudentViewSet)
urlpatterns = [path("api/", include(router.urls))]
