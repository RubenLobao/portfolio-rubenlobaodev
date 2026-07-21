function initNavigation() {
  const navbar = document.querySelector('.navbar');
  const toggle = document.querySelector('.navbar-toggle');
  const links = document.querySelector('.navbar-links');
  const navLinks = document.querySelectorAll('.navbar-link');

  if (toggle && links) {
    toggle.addEventListener('click', () => {
      links.classList.toggle('active');
    });
  }

  navLinks.forEach((link) => {
    link.addEventListener('click', () => {
      if (links) {
        links.classList.remove('active');
      }
    });
  });

  if (navbar) {
    let ticking = false;
    window.addEventListener('scroll', () => {
      if (!ticking) {
        requestAnimationFrame(() => {
          if (window.scrollY > 50) {
            navbar.style.backgroundColor = 'rgba(15, 15, 15, 0.95)';
            navbar.style.borderBottomColor = 'var(--color-surface-hover)';
          } else {
            navbar.style.backgroundColor = 'rgba(15, 15, 15, 0.85)';
            navbar.style.borderBottomColor = 'var(--color-surface)';
          }
          ticking = false;
        });
        ticking = true;
      }
    });
  }
}

document.addEventListener('DOMContentLoaded', initNavigation);
