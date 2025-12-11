from typing import Any
from myapp.models import Post
from django.core.management.base import BaseCommand

class Command(BaseCommand):
    help = "Command on Completed"
    def handle(self, *args:Any, **options:Any):
        titles = [
        "Morning in the Mountains",
        "Urban Exploration",
        "Ocean Calm",
        "Tech Innovations",
        "Cultural Heritage",
        "Culinary Journeys",
        "Wildlife Wonders",
        "Artistic Expression"
    ]
        contents = [
        "The crisp air and golden sunrise over the peaks remind us of nature's quiet power.",
        "Cities are alive with stories — every street corner holds a piece of history and culture.",
        "The sound of waves and the endless horizon bring peace to the restless mind.",
        "From AI to robotics, technology is reshaping the way we live and connect.",
        "Traditions passed down through generations keep communities strong and identities alive.",
        "Food is a universal language — each dish tells a story of its origin and people.",
        "Observing animals in their natural habitat reminds us of the beauty of biodiversity.",
        "Art allows us to see the world through another's eyes, sparking imagination and empathy."
    ]
        image_urls = [
        "https://images.unsplash.com/photo-1501785888041-af3ef285b470",
        "https://images.unsplash.com/photo-1494526585095-c41746248156",
        "https://images.unsplash.com/photo-1507525428034-b723cf961d3e",
        "https://images.unsplash.com/photo-1518770660439-4636190af475",
        "https://images.unsplash.com/photo-1724398915427-edc535c546fe?q=80&w=1330&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D",
        "https://images.unsplash.com/photo-1504674900247-0877df9cc836",
        "https://images.unsplash.com/photo-1500530855697-b586d89ba3ee",
        "https://www.artmajeur.com/medias/hd/r/e/retne/artwork/12478196_abstract-painting-untitled-abstraction-1.jpg"
    ]

        for title,content,img_url in zip(titles, contents, image_urls):
           Post.objects.create(title=title, content=content, img_url=img_url) 
        self.stdout.write(self.style.SUCCESS('Success in completed Populate_post'))

