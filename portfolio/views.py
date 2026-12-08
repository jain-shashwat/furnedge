from django.shortcuts import get_object_or_404, render

from .models import Project


def project_list(request):
    projects = Project.objects.all()
    sector = request.GET.get('sector', '')
    if sector:
        projects = projects.filter(sector=sector)
    return render(request, 'portfolio/list.html', {
        'projects': projects,
        'sectors': Project.SECTORS,
        'active_sector': sector,
        'total': Project.objects.count(),
    })


def project_detail(request, slug):
    project = get_object_or_404(Project, slug=slug)
    more = Project.objects.filter(sector=project.sector).exclude(pk=project.pk)[:3]
    return render(request, 'portfolio/detail.html', {'project': project, 'more': more})
