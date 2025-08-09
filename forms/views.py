from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Tweet
from .forms import TweetForm

def create_tweet(request):
    if request.method == 'POST':
        tweet_text = request.POST['tweet_text']
        tweet_file = request.FILES.get('tweet_file', None)

        # Create a new tweet instance
        tweet = Tweet(text=tweet_text, file=tweet_file)

        # Check for forbidden words
        if tweet.contains_forbidden_words():
            # Block submission and display an error message
            messages.error(request, "Your tweet contains forbidden words and cannot be posted.")
            return redirect('')  # Stay on the same page

        # Save the tweet if it's valid
        tweet.save()
        messages.success(request, "Tweet posted successfully!")

        return redirect('')

    tweets = Tweet.objects.all()
    return render(request, 'forms.html', {'tweets': tweets})