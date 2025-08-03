from django.urls import path
from . import views
from django.contrib.auth.views import LoginView
from django.contrib.auth.views import LogoutView
from .views import SignUpView

app_name = 'tweetapp'

urlpatterns = [
    path("",views.listtweet,name='listtweet'),
    path("addtweet/",views.addtweet,name='addtweet'),
    path("addtweetbyform",views.addtweetbyform,name='addtweetbyform'),
    path("login/", LoginView.as_view(), name="login"),
    path('logout/', LogoutView.as_view(next_page='/'), name='logout'),
    path("signup/", SignUpView.as_view(), name="signup"),
    path("deletetweet/<int:id>",views.deletetweet,name="deletetweet")

] 
