from django.shortcuts import render, redirect, get_object_or_404       
from.models import Notepad
from.forms import NoteForm
from.tasks import send_created_note_email
from django.shortcuts import render, redirect, get_object_or_404

def note_list(request):
    notes = Notepad.objects.all()
    return render(request,  "note_list.html",  {"notes": notes})

def create_note(request):
    if request.method == "POST":
        form = NoteForm(request.POST)
        if form.is_valid():
            note = form.save()
            send_created_note_email.delay(note.title)
            return redirect("note_list")
    else:
        form = NoteForm()
    return render(request,  "create_note.html",  {"form": form})

def update_note(request, note_id):
    note = get_object_or_404(Notepad, note_id=note_id)
    if request.method == "POST":
        form = NoteForm(request.POST, instance=note)
        if form.is_valid():
            form.save()
            return redirect("note_list")
    else:
        form = NoteForm(instance=note)
    return render(request,  "update_note.html",  {"form": form})

def delete_note(request, note_id):
    note = get_object_or_404(Notepad, note_id=note_id)
    if request.method == "POST":
        note.delete()
        return redirect("note_list")
    return render(request,  "delete_note.html",  {"note": note})

