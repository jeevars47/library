from django.shortcuts import render,redirect
from apps.models import Book
from apps.forms import BookForm

def result(request):
    book = Book.objects.all()
    return render (request,'appfile/result.html',{'b':book})
def insert(request):
    form = BookForm()
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
    return render(request,'appfile/insert.html',{'forms':form})
def delete(request,id):
    book = Book.objects.get(id = id)
    book.delete()
    return redirect('/result')
def update(request,id):
    book = Book.objects.get(id = id)
    if request.method == "POST":
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
        return redirect('/result')
    return render(request,'appfile/update.html',{'b':book})
