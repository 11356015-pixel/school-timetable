from django.conf import settings
from django.db import models

class Course(models.Model):
    name= models.CharField(max_length=100,verbose_name="課程名稱")
    credits= models.IntegerField(verbose_name="學分數")
    is_required=models.BooleanField(default=True, verbose_name="是否必修")
    time_slot=models.CharField(max_length=50,verbose_name="上課時間",null=True,blank=True)

    def __str__(self):
        return f"{self.name} ({self.credits}學分)"

class UserSchedule(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="timetable_schedule",
        verbose_name="使用者",
    )
    schedule = models.JSONField(default=dict, blank=True, verbose_name="已排課程")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="最後更新時間")

    def __str__(self):
        return f"{self.user.username} 的課表"