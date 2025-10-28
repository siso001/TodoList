from django.db import models

from datetime import datetime, timedelta

PRIORITY_CHOICES = (
  (1, 'Low'),
  (2, 'Medium'),
  (3, 'High'),
)

class Tag(models.Model):
  title = models.CharField("タグ名", max_length=30)
  color = models.CharField("色", max_length=7, default="#ff4242")

  def __str__(self):
    return self.title

# class Color(models.Model):
#   name = models.CharField("名前", max_length=30)
#   color = models.CharField("色", max_length=7)

#   def __str__(self):
#     return self.name


class Todo(models.Model):
  title = models.CharField("タスク名", max_length=30)
  description = models.TextField("詳細", blank=True)
  deadline = models.DateField("締切")
  is_completed = models.BooleanField("完了", default=False)
  priority = models.IntegerField("優先度", choices=PRIORITY_CHOICES, default=2)
  tags = models.CharField("タグ", max_length=100, blank=True)
  color = models.CharField("色", max_length=7, default="#ff4242")
  
  def days_remaining(self):
    if self.deadline:
      delta = self.deadline - datetime.now().date()
      return delta.days
    return None

  def __str__(self):
    return self.title