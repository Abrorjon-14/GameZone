from django.db import models
from django.urls import reverse

class PublishedManager(models.Manager):
    def get_queryset(self):
        return super(PublishedManager, self).get_queryset().filter(status='published')

class GameCompany(models.Model):
    company_name = models.CharField(max_length=200)

    def __str__(self):
        return self.company_name

class Game(models.Model):
    STATUS_CHOICES = (
        ('draft', 'Draft'),
        ('published', 'Published'),
    )

    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique_for_date='created')
    company = models.ForeignKey(GameCompany, on_delete=models.CASCADE,null=True, blank=True)
    description = models.TextField()
    release_date = models.DateField(null=True, blank=True)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='draft')
    image = models.ImageField(upload_to='games/%Y/%m/%d', null=True, blank=True)

    def __str__(self):
        return self.title

    class Meta:
        ordering = ['title']

    def get_absolute_url(self):
        return reverse('game_detail', args=[self.slug])


    objects = models.Manager()
    published = PublishedManager()