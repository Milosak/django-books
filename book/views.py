from django.shortcuts import render, redirect, get_object_or_404
from .models import BookItemEntity
from django import forms

# formulář pro knihy
class BookForm(forms.ModelForm):
    class Meta:
        model = BookItemEntity
        fields = "__all__"

# seznam knih
def book_list(request):
    books = BookItemEntity.objects.all()
    return render(request, "book/list.html", {"books": books})

# přidání knihy
def book_create(request):
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("book_list")
    else:
        form = BookForm()
    return render(request, "book/form.html", {"form": form, "title": "Add Book"})

# editace knihy
def book_edit(request, pk):
    book = get_object_or_404(BookItemEntity, pk=pk)
    if request.method == "POST":
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect("book_list")
    else:
        form = BookForm(instance=book)
    return render(request, "book/form.html", {"form": form, "title": "Edit Book"})

# smazání knihy
def book_delete(request, pk):
    book = get_object_or_404(BookItemEntity, pk=pk)
    if request.method == "POST":
        book.delete()
        return redirect("book_list")
    return render(request, "book/delete.html", {"book": book})