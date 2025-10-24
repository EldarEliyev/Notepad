from django.db import models

class Notepad(models.Model):
    title = models.CharField(max_length=3000)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_active = models.BooleanField(default=False)
    is_pinned = models.BooleanField(default=False)

    def __str__(self):
        return self.title


class Like(models.Model):
    note = models.ForeignKey(Notepad, on_delete=models.CASCADE,  related_name="note_like")

    def __str__(self):
        return str(self.note)