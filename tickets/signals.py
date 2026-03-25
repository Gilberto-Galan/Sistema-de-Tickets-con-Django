from django.db.models.signals import post_delete, pre_save
from django.dispatch import receiver

from .models import Attachment


@receiver(post_delete, sender=Attachment)
def delete_attachment_file_on_row_delete(sender, instance: Attachment, **kwargs) -> None:
    # Elimina el archivo fisico cuando el registro se borra (incluye cascada por Ticket).
    if instance.file:
        instance.file.delete(save=False)


@receiver(pre_save, sender=Attachment)
def delete_old_attachment_file_on_change(sender, instance: Attachment, **kwargs) -> None:
    # Si se reemplaza un archivo existente, elimina el anterior para no dejar huerfanos.
    if not instance.pk:
        return

    try:
        old_instance = Attachment.objects.get(pk=instance.pk)
    except Attachment.DoesNotExist:
        return

    old_file = old_instance.file
    new_file = instance.file

    if old_file and old_file != new_file:
        old_file.delete(save=False)
