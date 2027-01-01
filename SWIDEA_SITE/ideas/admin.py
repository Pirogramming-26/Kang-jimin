from django.contrib import admin
from .models import Devtool, Idea, IdeaStar

# 등록
admin.site.register(Devtool)
admin.site.register(Idea)
admin.site.register(IdeaStar)