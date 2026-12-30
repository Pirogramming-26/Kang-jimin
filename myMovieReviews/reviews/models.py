from django.db import models
from django.conf import settings


class Director(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name

    


class Review(models.Model):
    title = models.CharField(max_length=50)
    director = models.ForeignKey(Director, on_delete=models.CASCADE
                                 , related_name='reviews')
    content = models.TextField()
    release_year = models.PositiveIntegerField(default = 2020)
    actor = models.CharField(max_length=50)
    GENRE_CHOICES = [('action', 'Action'),('comedy','Comedy'),
                     ('drama','Drama'),('romance', 'Romance'),
                     ('war','War'), ('thriller','Thriller')]
    genre = models.CharField(max_length=20, choices=GENRE_CHOICES)
    stars = models.DecimalField(max_digits=2,decimal_places=1,default=5.0)
    runningtime = models.PositiveIntegerField()
    poster = models.ImageField(
    upload_to="posters/",
    blank=True,
    null=True,
)

    def __str__(self):
            return self.title

    