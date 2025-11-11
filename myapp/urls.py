
from django.urls import path
import myapp
urlpatterns = [
    path('admin/', admin.site.urls),
    path('chat/<str:name>',)
]