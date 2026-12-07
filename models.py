from django.db import models

from django.template.loader import render_to_string
from wagtail.fields import RichTextField
from wagtail.models import Page
from wagtail.admin.panels import FieldPanel

def get_default_meeting():
    return render_to_string("agenda/defaults/meeting.html")

def get_default_agenda():
    return render_to_string("agenda/defaults/agenda.html")

class AgendaPage(Page):

    meeting=RichTextField(
            default=get_default_meeting,
            help_text="Edit the meeting info."
    )

    agenda=RichTextField(
            default=get_default_agenda,
            help_text="Edit the agenda."
    )

    content_panels = Page.content_panels + [
         FieldPanel("meeting"),
         FieldPanel("agenda"),
    ]
