from django.db import models
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.fields import GenericForeignKey
from stores.models import Product

# Create your models here.

class Tag(models.Model):
    name = models.CharField(max_length=255)
    
class TagItems(models.Model):
    tag = models.ForeignKey(Tag, on_delete=models.CASCADE)
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    content_id = GenericForeignKey('content_type', 'object_id')