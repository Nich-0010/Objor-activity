from django.db import models

# Define a Tweet model
class Tweet(models.Model):
    text = models.TextField()
    file = models.FileField(upload_to='', null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.text[:50]  # Return a shortened version of the tweet

    # Censor specific words
    def censor_text(self):
        censor_words = ['Shit', 'Fuck', 'Bobo']  # List of words to censor
        for word in censor_words:
            self.text = self.text.replace(word, '****')
        return self.text