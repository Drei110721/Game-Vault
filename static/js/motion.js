(() => {
    const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    const cards = [...document.querySelectorAll(".game-card")];
    const navigationLinks = [...document.querySelectorAll(".sidebar .nav-link")];
    const overviewPanels = [...document.querySelectorAll(".hero-section, .store-banner")];
    const revealItems = document.querySelectorAll(
        ".game-card, .content-section, .game-details, .game-info-grid, .empty-state, .store-banner, .hero, .hero-section, .game-content-section"
    );

    revealItems.forEach((item, index) => {
        item.classList.add("reveal-on-scroll");
        if (item.classList.contains("game-card")) {
            item.style.transitionDelay = `${Math.min(index % 6, 5) * 55}ms`;
        }
    });

    document.documentElement.classList.add("motion-ready");

    if ("IntersectionObserver" in window) {
        const observer = new IntersectionObserver((entries, currentObserver) => {
            entries.forEach((entry) => {
                if (entry.isIntersecting) {
                    entry.target.classList.add("is-visible");
                    currentObserver.unobserve(entry.target);
                }
            });
        }, { threshold: 0.12, rootMargin: "0px 0px -24px 0px" });

        revealItems.forEach((item) => observer.observe(item));
    } else {
        revealItems.forEach((item) => item.classList.add("is-visible"));
    }

    if (reduceMotion || !window.matchMedia("(hover: hover) and (pointer: fine)").matches) return;

    const addPointerDepth = (element, tiltX, tiltY, lift) => {
        let frame = 0;

        element.addEventListener("pointermove", (event) => {
            const bounds = element.getBoundingClientRect();
            const x = (event.clientX - bounds.left) / bounds.width;
            const y = (event.clientY - bounds.top) / bounds.height;

            element.style.setProperty("--pointer-x", `${x * 100}%`);
            element.style.setProperty("--pointer-y", `${y * 100}%`);

            cancelAnimationFrame(frame);
            frame = requestAnimationFrame(() => {
                element.style.transform = `perspective(1000px) rotateX(${(0.5 - y) * tiltX}deg) rotateY(${(x - 0.5) * tiltY}deg) translateY(-${lift}px)`;
            });
        });

        element.addEventListener("pointerleave", () => {
            cancelAnimationFrame(frame);
            element.style.transform = "";
        });
    };

    cards.forEach((card) => addPointerDepth(card, 9, 11, 5));
    overviewPanels.forEach((panel) => addPointerDepth(panel, 2.5, 3.5, 2));
    navigationLinks.forEach((link) => addPointerDepth(link, 2.5, 5, 1));
})();
