from django.db import models
from django.conf import settings


class Devtool(models.Model):
    name = models.CharField(max_length=50)
    kind = models.CharField(max_length=50)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class Idea(models.Model):
    title = models.CharField(max_length=50)
    image = models.ImageField(
    upload_to="images/",
    blank=True,
    null=True,
    )
    content = models.TextField()
    interest = models.PositiveIntegerField(default=5)
    devtool = models.ForeignKey(Devtool,
                                 on_delete=models.SET_NULL,
                                 null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

class IdeaStar(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
    )
    idea = models.ForeignKey(
        Idea,
        on_delete=models.CASCADE,
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "idea"],
                name="unique_user_idea_star",
            )
        ]