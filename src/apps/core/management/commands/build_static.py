import shutil
from pathlib import Path

from django.conf import settings
from django.core.management.base import BaseCommand
from django.template.loader import render_to_string

from apps.projects.models import Project


class Command(BaseCommand):
    help = 'Generate static site for GitHub Pages deploy'

    def handle(self, *args, **options):
        output_dir = settings.BASE_DIR.parent / 'dist'
        output_dir.mkdir(exist_ok=True)

        for entry in output_dir.iterdir():
            if entry.name == '.git':
                continue
            if entry.is_dir():
                shutil.rmtree(entry)
            else:
                entry.unlink()

        shutil.copytree(settings.BASE_DIR / 'static', output_dir / 'static')
        self.stdout.write(self.style.SUCCESS('Static files copied.'))

        media_root = Path(settings.MEDIA_ROOT)
        if media_root.exists():
            shutil.copytree(media_root, output_dir / 'media')
            self.stdout.write(self.style.SUCCESS('Media files copied.'))

        context = {
            'projects': Project.objects.prefetch_related('technologies').all(),
        }

        html = render_to_string('home/index.html', context)
        html = html.replace('/static/', 'static/').replace('/media/', 'media/')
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
