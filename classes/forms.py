from django import forms

from .models import Course


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ("name",)
        labels = {"name": "Class name"}


class InviteForm(forms.Form):
    emails = forms.CharField(
        required=False, widget=forms.Textarea(attrs={"rows": 8, "placeholder": "sam@school.edu, ana@school.edu\nor one per line, or paste straight from your email or a spreadsheet"}),
        label="Paste emails",
    )
    roster = forms.FileField(
        required=False, label="Or upload a roster (CSV)",
        help_text="Any CSV with an email column, like a class roster export from Canvas or Blackboard.",
        widget=forms.ClearableFileInput(attrs={"accept": ".csv,.txt,text/csv,text/plain"}),
    )

    def clean(self):
        data = super().clean()
        if not data.get("emails", "").strip() and not data.get("roster"):
            raise forms.ValidationError("Paste some email addresses or choose a roster file.")
        return data


class InstructorInviteForm(forms.Form):
    emails = forms.CharField(
        widget=forms.Textarea(attrs={"rows": 4, "placeholder": "colleague@university.edu\none per line, or separated by commas"}),
        label="Instructor emails",
    )
