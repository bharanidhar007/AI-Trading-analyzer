from django.contrib import admin
from .models import MasterProfile, CopyProfile, MasterTrade, FollowerTrade, Subscription, Invoice

admin.site.register(MasterProfile)
admin.site.register(CopyProfile)
admin.site.register(MasterTrade)
admin.site.register(FollowerTrade)
admin.site.register(Subscription)
admin.site.register(Invoice)
