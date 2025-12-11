from django.shortcuts import render
from django.http import HttpResponse
from myapp.models import Post



# Create your views here.

def home(request):
    news="Latest News Blog"
    title="JOMO"
    posts=Post.objects.all()
    return render(request,'intro.html',{'news':news,'title':title,'posts':posts})

def details(request,post_id):
    post=Post.objects.get(pk=post_id)
    return render(request,'details.html',{'post':post})


