from django import forms

from .models import Attachment, Comment, Ticket


class TicketForm(forms.ModelForm):
    class Meta:
        model = Ticket
        fields = ["title", "description", "priority", "status", "assigned_to"]
        widgets = {
            "description": forms.Textarea(attrs={"rows": 5}),
        }


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ["body", "is_internal"]
        widgets = {
            "body": forms.Textarea(attrs={"rows": 4, "placeholder": "Escribe un comentario..."}),
        }


class AttachmentForm(forms.ModelForm):
    class Meta:
        model = Attachment
        fields = ["file"]
