from django.urls import path, include
from rest_framework.routers import SimpleRouter
from post.views import PostSetView


router = SimpleRouter()
router.register('post', PostSetView)


urlpatterns = [
    path("", include(router.urls))
]
