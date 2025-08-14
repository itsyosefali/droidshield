from django.urls import path
from . import views
app_name="core"

urlpatterns = [
    path('',views.index,name='index'),
    path('upload/',views.upload, name='upload'),
    path("login/", views.login_view, name="login"),
    path("register/", views.register_view, name="register"),
    path("logout/", views.logout_view, name="logout"),
    path("apps/", views.apps_view, name="apps"),
    path("policy/", views.policy_view, name="policy"),
    path("scan/<uuid:scan_id>/", views.scan_detail, name="scan_detail"),
    path("scan/<uuid:scan_id>/start/", views.start_scan, name="start_scan"),
    path("tools/burpsuite/", views.burpsuite_info, name="burpsuite_info"),
    path("tools/frida/", views.frida_info, name="frida_info"),
    path("tools/mobsf/", views.mobsf_info, name="mobsf_info"),
    path("tools/objection/", views.objection_info, name="objection_info"),
    path("tools/zap/", views.zap_info, name="zap_info"),
]


