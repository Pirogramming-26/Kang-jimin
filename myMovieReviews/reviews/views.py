from django.shortcuts import get_object_or_404, render
from .models import Director, Review

def pg_review_list(request):
    reviews = Review.objects.all()

    genre = request.GET.get("genre")
    sort = request.GET.get("sort")
    query = request.GET.get("q", "")

    if genre:
        reviews = reviews.filter(genre=genre)

    if sort in ["title", "-stars", "runningtime"]:
        reviews = reviews.order_by(sort)

    if query:
        reviews=reviews.filter(title__icontains=query)

    return render(
        request,
        "reviews/pg_review_list.html",
        {"reviews": reviews, "query":query},
    )

def pg_review_detail(request, review_id):
    review = Review.objects.get(id=review_id)
    runtime_hours = review.runningtime//60
    runtime_minutes = review.runningtime % 60
    return render(request, "reviews/pg_review_detail.html", 
                  {"review": review, "runtime_hours":runtime_hours,
                   "runtime_minutes":runtime_minutes,})

def pg_director(request, director_id):
    director = Director.objects.get(id=director_id)
    return render(request, "reviews/pg_director.html", 
                  {"director": director})

