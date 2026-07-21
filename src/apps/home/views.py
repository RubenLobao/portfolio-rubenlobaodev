from django.views.generic import TemplateView

from apps.projects.models import Project


class HomeView(TemplateView):
    template_name = 'home/index.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['projects'] = Project.objects.prefetch_related('technologies').all()
        return context
