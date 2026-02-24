document.addEventListener('DOMContentLoaded', () => {

    // Set current year in footer
    document.getElementById('year').textContent = new Date().getFullYear();

    // Navbar scroll effect
    const navbar = document.getElementById('navbar');
    window.addEventListener('scroll', () => {
        if (window.scrollY > 50) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
    });

    // Intersection Observer for scroll animations (Reveal Effect)
    const revealElements = document.querySelectorAll('.reveal');

    const revealObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('active');
                // Optional: Stop observing once revealed
                // observer.unobserve(entry.target);
            }
        });
    }, {
        root: null,
        threshold: 0.15, // Trigger when 15% of the element is visible
        rootMargin: "0px"
    });

    revealElements.forEach(el => {
        revealObserver.observe(el);
    });

    // Initial check in case elements are already in viewport on load
    setTimeout(() => {
        revealElements.forEach(el => {
            const rect = el.getBoundingClientRect();
            if (rect.top <= window.innerHeight * 0.85) {
                el.classList.add('active');
            }
        });
    }, 100);

    // Lightbox Functionality
    const galleryImages = document.querySelectorAll('.gallery-item img');
    if (galleryImages.length > 0) {
        let currentIndex = 0;
        const imagesArray = Array.from(galleryImages);

        // Create lightbox elements
        const lightbox = document.createElement('div');
        lightbox.id = 'lightbox';
        lightbox.className = 'lightbox';

        const closeBtn = document.createElement('span');
        closeBtn.className = 'lightbox-close';
        closeBtn.innerHTML = '&times;';

        const prevBtn = document.createElement('span');
        prevBtn.className = 'lightbox-prev';
        prevBtn.innerHTML = '&#10094;';

        const nextBtn = document.createElement('span');
        nextBtn.className = 'lightbox-next';
        nextBtn.innerHTML = '&#10095;';

        const lightboxImg = document.createElement('img');
        lightboxImg.className = 'lightbox-content';
        lightboxImg.id = 'lightbox-img';

        lightbox.appendChild(closeBtn);
        lightbox.appendChild(prevBtn);
        lightbox.appendChild(nextBtn);
        lightbox.appendChild(lightboxImg);
        document.body.appendChild(lightbox);

        // Open lightbox on image click
        imagesArray.forEach((img, index) => {
            img.style.cursor = 'pointer';
            img.title = 'Click para ampliar';
            img.addEventListener('click', () => {
                currentIndex = index;
                showImage(currentIndex);
                lightbox.classList.add('active');
                document.body.style.overflow = 'hidden'; // Prevent background scrolling
            });
        });

        const showImage = (index) => {
            if (index < 0) {
                currentIndex = imagesArray.length - 1;
            } else if (index >= imagesArray.length) {
                currentIndex = 0;
            } else {
                currentIndex = index;
            }
            lightboxImg.src = imagesArray[currentIndex].src;
        };

        const closeLightbox = () => {
            lightbox.classList.remove('active');
            setTimeout(() => { lightboxImg.src = ''; }, 300); // Clear source after transition
            document.body.style.overflow = ''; // Restore scrolling
        };

        closeBtn.addEventListener('click', closeLightbox);

        prevBtn.addEventListener('click', (e) => {
            e.stopPropagation();
            showImage(currentIndex - 1);
        });

        nextBtn.addEventListener('click', (e) => {
            e.stopPropagation();
            showImage(currentIndex + 1);
        });

        // Close on clicking outside the image
        lightbox.addEventListener('click', (e) => {
            if (e.target === lightbox) {
                closeLightbox();
            }
        });

        // Keyboard navigation
        document.addEventListener('keydown', (e) => {
            if (!lightbox.classList.contains('active')) return;

            if (e.key === 'Escape') {
                closeLightbox();
            } else if (e.key === 'ArrowLeft') {
                showImage(currentIndex - 1);
            } else if (e.key === 'ArrowRight') {
                showImage(currentIndex + 1);
            }
        });
    }

    // FAQ Accordion Logic
    const faqItems = document.querySelectorAll('.faq-item');
    faqItems.forEach(item => {
        item.addEventListener('click', (e) => {
            // Permite el cierre normal
            if (item.hasAttribute('open')) {
                // El comportamiento por defecto cerrará el details, no necesitamos hacer nada
                return;
            }

            // Cierra todos los demás
            faqItems.forEach(otherItem => {
                if (otherItem !== item && otherItem.hasAttribute('open')) {
                    otherItem.removeAttribute('open');
                }
            });
        });
    });

    // Hero Title Rotation
    const heroTitle = document.getElementById('hero-title');
    if (heroTitle) {
        const phrases = [
            "Ampliá tu casa<br>en 20 días.",
            "Tu nuevo espacio,<br>sin obra tradicional.",
            "Arquitectura de autor<br>en tu jardín.",
            "Diseño premium,<br>montaje rápido.",
            "Una habitación extra,<br>cero estrés."
        ];
        let currentIndex = 0;

        setInterval(() => {
            // Fade out
            heroTitle.style.opacity = '0';

            setTimeout(() => {
                currentIndex = (currentIndex + 1) % phrases.length;
                heroTitle.innerHTML = phrases[currentIndex];
                // Fade in
                heroTitle.style.opacity = '1';
            }, 500); // Tiempo de desvanecimiento
        }, 6000); // Cambiar cada 6 segundos
    }

});
