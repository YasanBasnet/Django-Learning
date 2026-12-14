from django.db import models
import uuid
from django.contrib.auth.models import User
class Base(models.Model):
    reference_id =models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    created_by = models.ForeignKey(User, on_delete=models.PROTECT)
    created_at = models.DateTimeField()
    is_delete = models.BooleanField(default=False)

    class Meta:
        abstract = True