from django.contrib import admin
from django.urls import path,include

from django.conf import settings
from django.conf.urls.static import static

from .import views
urlpatterns = [
    
    path('',views.home),
    path("about/",views.about),
    path('register/',views.register),
    path('register/formsave',views.formsave),
    path('viewdata/',views.viewdata),
    # path('delete/<int:id',views.delete),
    path('delete/',views.delete),
    path('update/',views.update),
    path("update/form_update",views.form_update),
    path('login/',views.login),
    path("login_save/",views.login_save),
    path('logout/',views.logout),
    path('dashboard/',views.dashboard),
    path('add_cookie/',views.add_cookie),
    path('view_cookie',views.view_cookie),
    path('fileupload',views.fileupload),
    path('file_save',views.file_save),
    path('form',views.form),
    path('submit_eq',views.submit_eq),
    path('student_graph/', views.student_graph, name='student_graph'),
    path('view_image',views.view_image),
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)