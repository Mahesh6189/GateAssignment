from django.contrib import admin
from .models import Subject, Topic

admin.site.register(Subject)
admin.site.register(Topic)

admin.site.site_header = "GATE Question Bank Admin"
admin.site.site_title = "GATE Admin Portal"
admin.site.index_title = "Welcome to GATE Backend"