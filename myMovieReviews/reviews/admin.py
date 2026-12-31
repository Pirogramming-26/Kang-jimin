from django.contrib import admin
from .models import Director, Review

# 등록
admin.site.register(Director)
admin.site.register(Review)