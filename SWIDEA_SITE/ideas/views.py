from django.contrib.auth.decorators import login_required
from django.db.models import Count, Q
from django.http import JsonResponse
from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST

from .models import Idea, Devtool, IdeaStar


# 아이디어 관리
def idea_list(request):
    sort = request.GET.get('sort', '')
    field = request.GET.get('field', 'all')
    q = request.GET.get('q', '').strip()
    ideas = Idea.objects.all()

    if q:
        if field == 'title':
            ideas = ideas.filter(title__icontains=q)
        elif field == 'devtool':
            ideas = ideas.filter(devtool__name__icontains=q)
        else:
            # 전체 검색은 제목과 개발툴 이름 중 하나만 일치해도 표시합니다.
            ideas = ideas.filter(Q(title__icontains=q) | Q(devtool__name__icontains=q))

    if sort == 'stars':
        ideas = ideas.annotate(star_count=Count('ideastar')).order_by('-star_count', '-pk')
    elif sort == 'name':
        ideas = ideas.order_by('title', 'pk')
    elif sort == 'oldest':
        ideas = ideas.order_by('created_at', 'pk')
    else:
        ideas = ideas.order_by('-created_at', '-pk')

    # 정렬에는 전체 찜 수를, 별 표시에는 내 찜 목록만 사용합니다.
    starred_ids = set()
    if request.user.is_authenticated:
        starred_ids = set(IdeaStar.objects.filter(user=request.user).values_list('idea_id', flat=True))
    return render(request, 'ideas/idea_list.html', {
        'ideas': ideas, 'sort': sort, 'starred_ids': starred_ids,
        'field': field, 'q': q,
    })


# 아이디어 상세
def idea_detail(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    is_starred = request.user.is_authenticated and IdeaStar.objects.filter(
        user=request.user, idea=idea,
    ).exists()
    return render(request, 'ideas/idea_detail.html', {'idea': idea, 'is_starred': is_starred})


@login_required
@require_POST
def idea_star(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    stars = IdeaStar.objects.filter(user=request.user, idea=idea)

    if stars.exists():
        stars.delete()
        is_starred = False
    else:
        IdeaStar.objects.create(user=request.user, idea=idea)
        is_starred = True

    return JsonResponse({'is_starred': is_starred})


@login_required
@require_POST
def idea_interest(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    action = request.POST.get('action')

    if action == 'plus':
        idea.interest += 1
    elif action == 'minus':
        if idea.interest > 0:
            idea.interest -= 1
    else:
        return JsonResponse({'error': '잘못된 요청입니다.'}, status=400)

    idea.save()
    return JsonResponse({'interest': idea.interest})


# 아이디어 작성
@login_required
def idea_register(request):
    if request.method == 'POST':
        idea = Idea.objects.create(
            title=request.POST.get('title'),
            image=request.FILES.get('image'),
            content=request.POST.get('content'),
            interest=request.POST.get('interest'),
            devtool_id=request.POST.get('devtool'),
        )
        return redirect('idea-detail', pk=idea.pk)

    devtools = Devtool.objects.all()
    return render(request, 'ideas/idea_register.html', {'devtools': devtools})


# 아이디어 수정
@login_required
def idea_update(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    if request.method == 'POST':
        idea.title = request.POST.get('title')
        idea.content = request.POST.get('content')
        idea.interest = request.POST.get('interest')
        idea.devtool_id = request.POST.get('devtool')

        image = request.FILES.get('image')
        if image:
            idea.image = image

        idea.save()
        return redirect('idea-detail', pk=idea.pk)

    devtools = Devtool.objects.all()
    return render(request, 'ideas/idea_update.html', {'idea': idea, 'devtools': devtools})


# 아이디어 삭제
@login_required
def idea_delete(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    if request.method == 'POST':
        idea.delete()
        return redirect('idea-list')
    return render(request, 'ideas/idea_delete.html', {'idea': idea})


# 개발툴 관리
def devtool_list(request):
    devtools = Devtool.objects.all().order_by('-created_at')
    return render(request, 'devtools/devtool_list.html', {'devtools': devtools})


# 개발툴 상세
def devtool_detail(request, pk):
    devtool = get_object_or_404(Devtool, pk=pk)
    return render(request, 'devtools/devtool_detail.html', {'devtool': devtool})


# 개발툴 작성
@login_required
def devtool_register(request):
    if request.method == 'POST':
        devtool = Devtool.objects.create(
            name=request.POST.get('name'),
            kind=request.POST.get('kind'),
            content=request.POST.get('content'),
        )
        return redirect('devtool-detail', pk=devtool.pk)

    return render(request, 'devtools/devtool_register.html')


# 개발툴 수정
@login_required
def devtool_update(request, pk):
    devtool = get_object_or_404(Devtool, pk=pk)
    if request.method == 'POST':
        devtool.name = request.POST.get('name')
        devtool.kind = request.POST.get('kind')
        devtool.content = request.POST.get('content')
        devtool.save()
        return redirect('devtool-detail', pk=devtool.pk)

    return render(request, 'devtools/devtool_update.html', {'devtool': devtool})


# 개발툴 삭제
@login_required
def devtool_delete(request, pk):
    devtool = get_object_or_404(Devtool, pk=pk)
    if request.method == 'POST':
        devtool.delete()
        return redirect('devtool-list')
    return render(request, 'devtools/devtool_delete.html', {'devtool': devtool})
