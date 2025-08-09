from django import forms
from .models import tweet
import re


class TweetForm(forms.ModelForm):
    class Meta:
        model = tweet
        fields = ['tweet_text']

    def clean_tweet_text(self):
        tweet_text = self.cleaned_data.get('tweet_text')

        prohibited_words = ['Shit', 'Fuck', 'Bobo']
        for word in prohibited_words:
            if re.search(r'\b' + re.escape(word) + r'\b', tweet_text, re.IGNORECASE):
                raise forms.ValidationError(f"The word '{word}' is not allowed in your tweet.")

        return tweet_text

    def save(self, *args, **kwargs):
        self.tweet_text = self.censor_forbidden_words(self.tweet_text)
        super().save(*args, **kwargs)