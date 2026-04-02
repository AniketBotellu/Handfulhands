from django.shortcuts import render

# Create your views here.
from django.contrib.auth.views import LoginView
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required


class CustomerLoginView(LoginView):
    template_name = 'accounts/customer_login.html'

    def get_success_url(self):
        return '/'


class ProviderLoginView(LoginView):
    template_name = 'accounts/provider_login.html'

    def get_success_url(self):
        user = self.request.user

        if hasattr(user, 'service_provider'):
            return '/provider/dashboard/'
        return '/'


@login_required
def logout_view(request):
    logout(request)
    return redirect('/')