from pathlib import Path

frames = sorted(Path(__file__).parent.joinpath("frames").glob("frame_*.webp"))
steps = []
for i, f in enumerate(frames):
    loading = "eager" if i == 0 else "lazy"
    fetch = "high" if i == 0 else "auto"
    steps.append(
        f'      <div class="frame-step"><img src="frames/{f.name}" alt="" '
        f'loading="{loading}" decoding="async" fetchpriority="{fetch}"></div>'
    )

frame_html = "\n".join(steps)
frame_count = len(frames)

html = f"""<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>معماری | فضا، فرم و نور</title>
  <meta name="description" content="تجربه بصری معماری با اسکرول — هر فریم، یک نگاه تازه به فضا">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Vazirmatn:wght@100;200;300;400;500;600;700;800;900&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <a class="skip-link" href="#main">رفتن به محتوا</a>

  <header class="site-header">
    <div class="brand">مـعـمـار</div>
    <nav class="nav" aria-label="ناوبری اصلی">
      <a href="#intro">آغاز</a>
      <a href="#journey">سفر بصری</a>
      <a href="#philosophy">فلسفه</a>
      <a href="#contact">تماس</a>
    </nav>
  </header>

  <main id="main">
    <section class="hero" id="intro">
      <div class="hero__grid" aria-hidden="true"></div>
      <div class="hero__content">
        <p class="eyebrow">استودیو معماری</p>
        <h1>فضا را<br><span>زنده</span> ببینید</h1>
        <p class="hero__lead">با اسکرول، هر فریم ویدیو به یک تصویر تبدیل می‌شود — سفری از خط تا حجم، از نور تا سایه.</p>
        <a class="cta" href="#journey">شروع سفر بصری</a>
      </div>
      <div class="scroll-hint" aria-hidden="true">
        <span>اسکرول کنید</span>
        <div class="scroll-hint__line"></div>
      </div>
    </section>

    <section class="scroll-stage" id="journey" style="--frame-count: {frame_count}">
      <div class="frame-canvas" aria-label="انیمیشن معماری با اسکرول">
{frame_html}
      </div>

      <div class="scroll-overlays">
        <div class="scroll-overlays__inner">
          <div class="overlay overlay--top" aria-hidden="true">
            <div class="overlay__line"></div>
            <p class="overlay__tag">فریم به فریم</p>
          </div>

          <div class="caption caption--1">
            <span class="caption__num">۰۱</span>
            <h2>خطوط اولیه</h2>
            <p>هر پروژه معماری با یک خط شروع می‌شود — ساده، دقیق، بی‌پرده.</p>
          </div>

          <div class="caption caption--2">
            <span class="caption__num">۰۲</span>
            <h2>حجم و فضا</h2>
            <p>دیوارها نه مرز، بلکه ریتم هستند. نور، معمار خاموش فضاست.</p>
          </div>

          <div class="caption caption--3">
            <span class="caption__num">۰۳</span>
            <h2>جزئیات</h2>
            <p>در مقیاس انسان، جزئیات معنا می‌گیرند — بافت، مصالح، اتصال.</p>
          </div>

          <div class="progress" aria-hidden="true">
            <div class="progress__bar"></div>
            <span class="progress__label">پیشرفت نمایش</span>
          </div>
        </div>
      </div>
    </section>

    <section class="philosophy" id="philosophy">
      <div class="philosophy__inner">
        <div class="philosophy__intro">
          <p class="eyebrow">فلسفه طراحی</p>
          <h2>معماری، روایت سکوت</h2>
          <p>ما فضا را نه به‌عنوان جعبه، بلکه به‌عنوان تجربه‌ای زنده طراحی می‌کنیم. هر پروژه، گفت‌وگویی میان زمین، نور و انسان است.</p>
        </div>

        <div class="cards">
          <article class="card card--parallax" style="--parallax: 0.15">
            <span class="card__index">۱</span>
            <h3>فرم</h3>
            <p>هندسه‌ای که در سکوت سخن می‌گوید و در حرکت دیده می‌شود.</p>
          </article>
          <article class="card card--parallax" style="--parallax: 0.25">
            <span class="card__index">۲</span>
            <h3>نور</h3>
            <p>نور طبیعی، ماده‌ای است که هر ساعت فضا را بازنویسی می‌کند.</p>
          </article>
          <article class="card card--parallax" style="--parallax: 0.35">
            <span class="card__index">۳</span>
            <h3>مصالح</h3>
            <p>سنگ، چوب، شیشه — هر کدام حافظه‌ای از مکان و زمان.</p>
          </article>
        </div>
      </div>
    </section>

    <section class="stats">
      <div class="stats__item">
        <strong>+۱۲۰</strong>
        <span>پروژه اجراشده</span>
      </div>
      <div class="stats__item">
        <strong>۱۸</strong>
        <span>سال تجربه</span>
      </div>
      <div class="stats__item">
        <strong>۹</strong>
        <span>جایزه معماری</span>
      </div>
    </section>

    <section class="contact" id="contact">
      <div class="contact__content">
        <p class="eyebrow">همکاری</p>
        <h2>پروژه بعدی شما</h2>
        <p>برای مشاوره طراحی و معماری با ما در تماس باشید.</p>
        <a class="cta cta--light" href="mailto:studio@memar.ir">studio@memar.ir</a>
      </div>
    </section>
  </main>

  <footer class="site-footer">
    <p>© ۱۴۰۵ استودیو معماری — طراحی با HTML و CSS</p>
  </footer>
</body>
</html>"""

Path(__file__).parent.joinpath("index.html").write_text(html, encoding="utf-8")
print(f"index.html written with {frame_count} frames")
