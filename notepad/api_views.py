from django.shortcuts import get_object_or_404
from rest_framework.decorators import api_view
from .serializers import NoteSerializer
from .models import Notepad, Like
from rest_framework.response import Response
from rest_framework import status


@api_view(['POST'])
def toggle_note_like(request, pk):
    try:
        note = Notepad.objects.get(pk=pk)
    except Notepad.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    like = Like.objects.filter(note=note).first()

    if like:
        like.delete()
        message = "Unliked"
    else:
        Like.objects.create(note=note)
        message = "Liked Successfully"

    return Response({"message": message, "like_count": note.note_like.count()})

@api_view(['GET'])
def note_list(request):
    notes = Notepad.objects.all()
    serializer = NoteSerializer(notes, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def create_note(request):
    serializer = NoteSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def note_detail(request, pk):
    note = get_object_or_404(Notepad, pk=pk)
    serializer = NoteSerializer(note)
    return Response(serializer.data)


@api_view(['PUT'])
def update_note(request, pk):
    note = get_object_or_404(Notepad, pk=pk)
    serializer = NoteSerializer(note, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['PATCH'])
def note_partial_update(request, pk):
    note = get_object_or_404(Notepad, pk=pk)
    serializer = NoteSerializer(note, data=request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['DELETE'])
def delete_note(request, pk):
    note = get_object_or_404(Notepad, pk=pk)
    note.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


@api_view(['GET'])
def note_search(request, keyword):
    notes = Notepad.objects.filter(title__icontains=keyword)
    serializer = NoteSerializer(notes, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def note_latest(request):
    note = Notepad.objects.order_by('-created_at').first()
    if note:
        serializer = NoteSerializer(note)
        return Response(serializer.data)
    return Response({}, status=status.HTTP_404_NOT_FOUND)


@api_view(['GET'])
def note_count(request):
    count = Notepad.objects.count()
    return Response({'count': count})


@api_view(['DELETE'])
def note_delete_all(request):
    Notepad.objects.all().delete()
    return Response(status=status.HTTP_204_NO_CONTENT)
