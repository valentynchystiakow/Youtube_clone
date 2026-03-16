from django.shortcuts import redirect
from django.contrib.auth import login
from django.views.generic import CreateView
from django.urls import reverse_lazy

# imports forms
from .forms import CustomUserCreationForm

# views
# creates register view function that renders the registration form and handles user registration
class RegisterView(CreateView):
    # specifies the form class, template, and success URL for the registration view
    form_class = CustomUserCreationForm
    template_name = "accounts/register.html"
    success_url = reverse_lazy("accounts:login")

    # defines dispatch method to redirect authenticated users to the home page
    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect("/")
        return super().dispatch(request, *args, **kwargs)

    # defines form_valid that validates the form, logs in the user, and redirects to the home page after successful registration
    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        return redirect("/")