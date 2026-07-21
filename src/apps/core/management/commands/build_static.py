import os
import shutil
from pathlib import Path
from django.core.management.base import BaseCommand
from django.template.loader import render_to_string
from django.conf import settings
from apps.projects.models import Project


class Command(BaseCommand):
    help = 'Generate static site for GitHub Pages deploy'

    def handle(self, *args, **options):
        output_dir = settings.BASE_DIR.parent / 'dist'

        if output_dir.exists():
            shutil.rmtree(output_dir)

        static_dir = output_dir / 'static'
        shutil.copytree(settings.BASE_DIR / 'static', static_dir)
        self.stdout.write(self.style.SUCCESS('Static files copied.'))

        context = {
            'projects': Project.objects.prefetch_related('technologies').all(),
        }

        html = render_to_string('home/index.html', context)
        html = html.replace('/static/', 'static/')
        (output_dir / 'index.html').write_text(html, encoding='utf-8')
        self.stdout.write(self.style.SUCCESS('index.html generated.'))

        robots = render_to_string('base/robots.txt')
        (output_dir / 'robots.txt').write_text(robots, encoding='utf-8')

        css_files = Path(settings.BASE_DIR / 'static' / 'css').glob('*.css')
        for css_file in css_files:
            content = css_file.read_text(encoding='utf-8')
            if '/static/' in content:
                content = content.replace('/static/', '../')
                (output_dir / 'static' / 'css' / css_file.name).write_text(content, encoding='utf-8')

        self.stdout.write(self.style.SUCCESS(f'Site generated at {output_dir}'))
