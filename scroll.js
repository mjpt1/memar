(function () {
  "use strict";

  const stage = document.getElementById("journey");
  if (!stage) return;

  const canvas = document.getElementById("frame-canvas");
  const ctx = canvas.getContext("2d", { alpha: false });
  const frameCount = Number(stage.dataset.frameCount) || 192;
  const framePaths = Array.from({ length: frameCount }, (_, i) =>
    `frames/frame_${String(i).padStart(4, "0")}.webp`
  );

  const images = framePaths.map((src) => {
    const img = new Image();
    img.decoding = "async";
    img.src = src;
    return img;
  });

  const progressBar = document.querySelector(".progress__bar-fill");
  const frameLabel = document.querySelector(".frame-counter__current");
  const parallaxEls = stage.querySelectorAll("[data-parallax]");
  const captions = stage.querySelectorAll(".caption");

  let currentIndex = -1;
  let ticking = false;
  let dpr = Math.min(window.devicePixelRatio || 1, 2);

  function resizeCanvas() {
    const rect = canvas.getBoundingClientRect();
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    canvas.width = Math.round(rect.width * dpr);
    canvas.height = Math.round(rect.height * dpr);
    if (currentIndex >= 0) drawFrame(currentIndex);
  }

  function coverDraw(img) {
    const cw = canvas.width;
    const ch = canvas.height;
    const ir = img.naturalWidth / img.naturalHeight;
    const cr = cw / ch;
    let dw, dh, dx, dy;

    if (ir > cr) {
      dh = ch;
      dw = dh * ir;
      dx = (cw - dw) / 2;
      dy = 0;
    } else {
      dw = cw;
      dh = dw / ir;
      dx = 0;
      dy = (ch - dh) / 2;
    }

    ctx.drawImage(img, dx, dy, dw, dh);
  }

  function drawFrame(index) {
    const img = images[index];
    if (!img || !img.complete || !img.naturalWidth) return;
    coverDraw(img);
    currentIndex = index;
  }

  function getProgress() {
    const rect = stage.getBoundingClientRect();
    const scrollable = stage.offsetHeight - window.innerHeight;
    if (scrollable <= 0) return 0;
    const scrolled = Math.min(Math.max(-rect.top, 0), scrollable);
    return scrolled / scrollable;
  }

  function updateCaptions(progress) {
    const ranges = [
      [0, 0.28],
      [0.28, 0.58],
      [0.58, 0.95],
    ];

    captions.forEach((caption, i) => {
      const [start, end] = ranges[i] || [0, 0];
      const mid = (start + end) / 2;
      const fade = 0.08;
      let opacity = 0;
      let translate = 24;

      if (progress >= start && progress <= end) {
        if (progress < mid) {
          const t = (progress - start) / (mid - start);
          opacity = Math.min(1, t / fade);
          translate = 24 * (1 - Math.min(1, t / fade));
        } else {
          const t = (progress - mid) / (end - mid);
          opacity = Math.max(0, 1 - t / fade);
          translate = -16 * Math.min(1, t / fade);
        }
      }

      let transform = `translate3d(0, ${translate}px, 0)`;

      if (caption.classList.contains("caption--2")) {
        transform = `translate3d(0, calc(-50% + ${translate}px), 0)`;
      } else if (caption.classList.contains("caption--3")) {
        const centered = window.innerWidth > 768;
        transform = centered
          ? `translate3d(50%, ${translate}px, 0)`
          : `translate3d(0, ${translate}px, 0)`;
      }

      caption.style.opacity = String(opacity);
      caption.style.transform = transform;
    });
  }

  function update() {
    ticking = false;
    const progress = getProgress();
    const index = Math.min(
      frameCount - 1,
      Math.max(0, Math.floor(progress * (frameCount - 1)))
    );

    if (index !== currentIndex) drawFrame(index);

    if (progressBar) progressBar.style.transform = `scaleX(${progress})`;
    if (frameLabel) frameLabel.textContent = String(index + 1).padStart(3, "0");

    const rect = stage.getBoundingClientRect();
    const scrolled = Math.max(-rect.top, 0);

    parallaxEls.forEach((el) => {
      const speed = Number(el.dataset.parallax) || 0.2;
      const y = scrolled * speed * -0.15;
      const x = (el.dataset.parallaxX ? scrolled * Number(el.dataset.parallaxX) * 0.08 : 0);
      el.style.transform = `translate3d(${x}px, ${y}px, 0)`;
    });

    updateCaptions(progress);
    stage.style.setProperty("--scroll-progress", progress);
  }

  function onScroll() {
    if (!ticking) {
      ticking = true;
      requestAnimationFrame(update);
    }
  }

  Promise.all(
    images.slice(0, 12).map(
      (img) =>
        new Promise((resolve) => {
          if (img.complete) resolve();
          else img.onload = img.onerror = resolve;
        })
    )
  ).then(() => {
    resizeCanvas();
    update();
  });

  images.forEach((img, i) => {
    if (i >= 12) {
      img.onload = () => {
        if (i === currentIndex) drawFrame(i);
      };
    }
  });

  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", () => {
    resizeCanvas();
    onScroll();
  });

  if ("ResizeObserver" in window) {
    new ResizeObserver(resizeCanvas).observe(canvas);
  }
})();
