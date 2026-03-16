# imports libraries
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

# creates custom user registration form
class CustomUserCreationForm(UserCreationForm):

    # specifies the fields to be included in the form
    class Meta:
        model = User
        fields = ("username", "email", "password1", "password2")
    

    # creates method to save the user instance to the database with the email field
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data["email"]
        if commit:
            user.save()
        return user