from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('profile/', views.profile, name='profile'),
    path('book/<int:package_id>/', views.book_package, name='book_package'),
    path('package/<int:package_id>/', views.package_detail, name='package_detail'),
    path('change-password/', views.change_password, name='change_password'),
    path('booking-history/', views.booking_history, name='booking_history'),
    path('confirm-net-payment/<int:payment_id>/', views.confirm_net_payment, name='confirm_net_payment'),
]
