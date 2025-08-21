from django.shortcuts import render, redirect
from django.urls import reverse_lazy

from .models import Category, Cinema, Comment, Profile, FavoriteCinema
from .forms import DesignForm, LoginForm, RegisterForm, CommentForm, EditAccountForm, EditProfileForm
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.contrib.auth import login, logout
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin


# Create your views here.

# def index(request):
#     # From db this function taking all categories
#     cinemas = Cinema.objects.all()
#     context = {
#         'title': 'Main Page: LoftLuxe',
#         'cinemas': cinemas
#
#     }
#
#     return render(request, 'design/index.html', context)


class CinemaListview(ListView):
    model = Cinema  # For which model is class
    template_name = 'design/index.html'  # For which page is class
    context_object_name = 'cinemas'  # By which name we will call the class

    extra_context = {
        'title': 'Main Page: LoftLuxe'

    }


# def category_view(request, pk):
#     cinemas = Cinema.objects.filter(category_id=pk)
#     category = Category.objects.get(pk=pk)
#
#     context = {
#         'title': f'Designs: {category.title}',
#         'cinemas': cinemas
#
#     }
#
#     return render(request, 'design/index.html', context)


class CinemaListByCategory(CinemaListview):

    # Class method that we can get  designs by categories
    def get_queryset(self):
        cinemas = Cinema.objects.filter(category_id=self.kwargs['pk'])
        return cinemas

    def get_context_data(self, *, object_list=None, **kwargs):
        context = super().get_context_data()
        category = Category.objects.get(pk=self.kwargs['pk'])
        context['title'] = f'Designs: {category.title}'
        return context


# Function for design page
# def design_view(request, pk):
#     cinema = Cinema.objects.get(pk=pk)
#     cinemas = Cinema.objects.all()[::-1][:4]
#     context = {
#         'title': f'Design: {cinema.title}',
#         'cinema': cinema,
#         'cinemas': cinemas
#     }
#
#     return render(request, 'design/design_detail.html', context)


class CinemaDetailView(DetailView):
    model = Cinema
    context_object_name = 'cinema'
    template_name = 'design/design_detail.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data()
        cinema = Cinema.objects.get(pk=self.kwargs['pk'])
        cinema.views += 1
        cinema.save()
        cinemas = Cinema.objects.all()[::-1][:4]
        context['title'] = f'Designs: {cinema.title}'
        context['cinemas'] = cinemas
        context['comments'] = Comment.objects.filter(cinema=cinema)

        if self.request.user.is_authenticated:  # If user.is_authenticated than is gonna see Comment form
            context['form'] = CommentForm()
        return context


# Function to add design in web page

# def add_cinema(request):
#     if request.method == 'POST':
#         form = DesignForm(request.POST, request.FILES)
#         if form.is_valid():
#             cinema = Cinema.objects.create(**form.cleaned_data)
#             cinema.save()
#             return redirect('cinema', cinema.pk)
#
#     else:
#         form = DesignForm()
#
#     context = {
#         'title': 'Add design',
#         'form': form
#     }
#
#     return render(request, 'design/add_design.html', context)


class NewCinema(CreateView):
    form_class = DesignForm
    template_name = 'design/add_design.html'
    extra_context = {
        'title': 'Add design'
    }

    # Method for adding author to design
    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)


class CinemaUpdate(UpdateView):
    model = Cinema
    form_class = DesignForm
    template_name = 'design/add_design.html'
    extra_context = {
        'title': 'Edit design'
    }


class SearchCinema(CinemaListview):
    def get_queryset(self):
        word = self.request.GET.get('q')
        cinemas = Cinema.objects.filter(title__icontains=word.lower()) or Cinema.objects.filter(
            title__icontains=word.capitalize())
        return cinemas


class CinemaDelete(DeleteView):
    model = Cinema
    context_object_name = 'cinema'
    success_url = reverse_lazy('index')


def user_login(request):
    if request.method == 'POST':
        login_form = LoginForm(data=request.POST)  # Getting info about user what he put in
        if login_form.is_valid():
            user = login_form.get_user()
            if user:
                login(request, user)
                messages.success(request, 'Successful Login')
                return redirect('index')
            else:
                messages.error(request, 'Wrong Login or Password')
                return redirect('login')
        else:
            messages.error(request, 'Wrong Login or Password')
            return redirect('login')


    else:
        login_form = LoginForm()  # Here we will put login class

    context = {
        'title': 'Login to your account',
        'login_form': login_form

    }
    if not request.user.is_authenticated:  # If user is not authenticated  he can go to login page
        return render(request, 'design/login.html', context)
    else:
        return redirect('index')


def user_logout(request):
    logout(request)
    messages.warning(request, 'You logged out')
    return redirect('index')


def register_user(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            # After registration user profile needs to be created
            profile = Profile.objects.create(user=user)
            profile.save()

            messages.success(request, 'Registration is successful')
            return redirect('login')
        else:
            for field in form.errors:
                messages.error(request, form.errors[field].as_text())
                return redirect('register')
    else:
        form = RegisterForm()  # Form  for registration

    context = {

        'title': 'Registration',
        'form': form

    }
    if not request.user.is_authenticated:
        return render(request, 'design/register.html', context)
    else:
        return redirect('index')


# Function to save comment
def save_comment(request, pk):
    form = CommentForm(request.POST)
    if form.is_valid():
        comment = form.save(commit=False)
        comment.cinema = Cinema.objects.get(pk=pk)  # For which video is the comment
        comment.user = request.user  # From request which user
        comment.save()
        messages.success(request, 'Your comment is saved')
        return redirect('cinema', pk)


#     Function for profile page

def profile_view(request, pk):
    profile = Profile.objects.get(user_id=pk)
    cinemas = Cinema.objects.filter(author_id=pk)
    most_viewed = cinemas.order_by('-views')[:1][0]
    recent_cinema = cinemas.order_by('-created_at')[:1][0]

    context = {
        'title': f'Profile: {request.user.username}',
        'profile': profile,
        'most_viewed': most_viewed,
        'recent_cinema': recent_cinema
    }

    return render(request, 'design/profile.html', context)


# Function for user account editing page
def edit_account_view(request):
    if request.method == 'POST':
        form = EditAccountForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Account data is changed')
            return redirect('profile', request.user.pk)
        else:
            for field in form.errors:
                messages.error(request, form.errors[field].as_text())
                return redirect('change')

    else:
        form = EditAccountForm(instance=request.user)

    context = {
        'title': f'Account Changes: {request.user.username}',
        'form': form
    }

    return render(request, 'design/change.html', context)


def edit_profile_view(request):
    if request.method == 'POST':
        form = EditProfileForm(request.POST, request.FILES, instance=request.user.profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile data is changed')
            return redirect('profile', request.user.pk)
        else:
            for field in form.errors:
                messages.error(request, form.errors[field].as_text())
                return redirect('change')

    else:
        form = EditProfileForm(instance=request.user.profile)

    context = {
        'title': f'Profile Changes: {request.user.username}',
        'form': form
    }

    return render(request, 'design/change.html', context)


# Function to add favorite design

def save_favorite_cinema(request, pk):
    if request.user.is_authenticated:
        user = request.user
        cinema = Cinema.objects.get(pk=pk)
        favorite_cinema = FavoriteCinema.objects.filter(user=user)
        if user:
            if cinema not in [i.cinema for i in favorite_cinema]:
                FavoriteCinema.objects.create(user=user, cinema=cinema)
                messages.success(request, 'Design has been added to favorites')
            else:
                fav_cinema = FavoriteCinema.objects.get(user=user, cinema=cinema)
                fav_cinema.delete()
                messages.warning(request, 'Design successfully deleted')




    else:
        messages.error(request, 'Login to add favorite design')

    page = request.META.get('HTTP_REFERER', '_design_card')
    return redirect(page)


class FavoriteCinemaView(LoginRequiredMixin, ListView):
    model = FavoriteCinema
    context_object_name = 'cinemas'
    template_name = 'design/favorite.html'
    login_url = 'index'

    #     Method to get a favorite design and its user
    def get_queryset(self):
        user = self.request.user
        favorite_cinemas = FavoriteCinema.objects.filter(user=user)
        cinemas = [i.cinema for i in favorite_cinemas]
        return cinemas


#  Function for cart page

def cart(request):
    context = {

        'title': 'My cart'
    }

    return render(request, 'design/cart.html', context)
