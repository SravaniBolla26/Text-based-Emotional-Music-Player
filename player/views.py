from django.shortcuts import render
from .models import MoodHistory


def home(request):
    mood = ""
    song = ""

    if request.method == "POST":
        text = request.POST.get("feeling", "").lower()

        if "happy" in text or "good" in text or "great" in text:
            mood = "Happy 😊"
            song = "player/music/happy.mp3"

        elif "sad" in text or "down" in text or "unhappy" in text:
            mood = "Sad 😔"
            song = "player/music/sad.mp3"

        else:
            mood = "Calm 😌"
            song = "player/music/calm.mp3"

        # Save the mood history
        MoodHistory.objects.create(
            user_text=text,
            mood=mood,
            song=song
        )

    return render(request, "player/index.html", {
        "mood": mood,
        "song": song
    })
