from tortoise.models import Model
from tortoise.fields import IntField, CharField, BooleanField, DateField


class Todo(Model):
    id = IntField(pk=True)
    task = CharField(max_length=100, null=False)
    done = BooleanField(default=False, null=False)
    priority = CharField(max_length=50, null=False)
    due_date = DateField(null=True)