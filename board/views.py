from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, DetailView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import Ad, Response

class AdList(ListView): model = Ad; template_name = 'board/ad_list.html'; context_object_name = 'ads'
class AdDetail(DetailView): model = Ad; template_name = 'board/ad_detail.html'

class AdCreate(LoginRequiredMixin, CreateView):
    model = Ad; fields = ['category', 'title', 'content']; template_name = 'board/ad_form.html'
    def form_valid(self, form): form.instance.author = self.request.user; return super().form_valid(form)
    success_url = '/'

def add_response(request, pk):
    ad = get_object_or_404(Ad, id=pk)
    if request.method == 'POST':
        Response.objects.create(ad=ad, author=request.user, text=request.POST.get('text'))
        return redirect('ad_detail', pk=pk)
    return render(request, 'board/response_form.html', {'ad': ad})

class ResponseDashboard(LoginRequiredMixin, ListView):
    model = Response; template_name = 'board/dashboard.html'; context_object_name = 'responses'
    def get_queryset(self): return Response.objects.filter(ad__author=self.request.user).order_by('-created_at')

def accept_response(request, pk):
    resp = get_object_or_404(Response, id=pk)
    resp.status = True; resp.save()
    return redirect('dashboard')

def delete_response(request, pk):
    get_object_or_404(Response, id=pk).delete()
    return redirect('dashboard')
