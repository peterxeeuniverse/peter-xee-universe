from flask import Flask, render_template_string, jsonify
import os

app = Flask(__name__)

PAGE = r"""
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <meta name="theme-color" content="#050816">
  <meta name="description" content="PETER XEE UNIVERSE — Impossible Visuals. Explore games, AI experiments and futuristic digital creations.">
  <title>PETER XEE UNIVERSE | Impossible Visuals</title>

  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@400;500;600;700;800&family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">

  <style>
    :root {
      --bg: #050816;
      --panel: #0b1225;
      --blue: #00aaff;
      --cyan: #00e5ff;
      --text: #f4f8ff;
      --muted: #9aa9c2;
      --border: rgba(0,170,255,.2);
    }

    * { box-sizing: border-box; margin: 0; padding: 0; }

    html { scroll-behavior: smooth; }

    body {
      background:
        radial-gradient(ellipse at 50% 0%, rgba(0,100,255,.16), transparent 48%),
        var(--bg);
      color: var(--text);
      font-family: Inter, sans-serif;
      overflow-x: hidden;
    }

    a { color: inherit; text-decoration: none; }

    .grid-bg {
      position: fixed;
      inset: 0;
      z-index: -1;
      pointer-events: none;
      opacity: .15;
      background-image:
        linear-gradient(rgba(0,170,255,.12) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0,170,255,.12) 1px, transparent 1px);
      background-size: 45px 45px;
      mask-image: linear-gradient(to bottom, black, transparent 85%);
    }

    .navbar {
      width: 100%;
      position: fixed;
      top: 0;
      left: 0;
      z-index: 100;
      background: rgba(5,8,22,.86);
      backdrop-filter: blur(18px);
      border-bottom: 1px solid var(--border);
    }

    .nav-inner {
      max-width: 1180px;
      margin: auto;
      padding: 17px 22px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 20px;
    }

    .brand {
      font-family: Orbitron, sans-serif;
      font-size: 16px;
      font-weight: 800;
      letter-spacing: 1px;
      color: white;
    }

    .brand span { color: var(--blue); }

    .nav-links {
      display: flex;
      gap: 25px;
      align-items: center;
    }

    .nav-links a {
      font-size: 12px;
      color: var(--muted);
      transition: .2s;
    }

    .nav-links a:hover { color: var(--cyan); }

    .menu-btn {
      display: none;
      color: white;
      border: 1px solid var(--border);
      background: var(--panel);
      border-radius: 8px;
      padding: 8px 12px;
      font-size: 20px;
    }

    .hero {
      min-height: 760px;
      padding: 170px 22px 110px;
      display: flex;
      align-items: center;
      justify-content: center;
      text-align: center;
      position: relative;
    }

    .hero-content { max-width: 900px; }

    .eyebrow {
      display: inline-block;
      color: var(--cyan);
      border: 1px solid var(--border);
      background: rgba(0,170,255,.07);
      border-radius: 50px;
      padding: 9px 16px;
      font-size: 10px;
      letter-spacing: 3px;
      margin-bottom: 27px;
    }

    h1 {
      font-family: Orbitron, sans-serif;
      font-size: clamp(35px, 8vw, 76px);
      line-height: 1.12;
      letter-spacing: -2px;
      text-shadow: 0 0 35px rgba(0,170,255,.25);
    }

    h1 span {
      color: var(--blue);
      display: block;
    }

    .hero p {
      max-width: 610px;
      margin: 25px auto 32px;
      color: var(--muted);
      line-height: 1.8;
      font-size: 15px;
    }

    .actions {
      display: flex;
      justify-content: center;
      gap: 13px;
      flex-wrap: wrap;
    }

    .btn {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      padding: 14px 22px;
      border-radius: 7px;
      font-size: 12px;
      font-weight: 800;
      letter-spacing: 1px;
      transition: .25s;
    }

    .btn-primary {
      color: #00101d;
      background: linear-gradient(100deg, var(--blue), var(--cyan));
      box-shadow: 0 0 25px rgba(0,170,255,.2);
    }

    .btn-outline {
      border: 1px solid var(--border);
      color: white;
      background: rgba(255,255,255,.025);
    }

    .btn:hover { transform: translateY(-3px); }

    .scroll-note {
      position: absolute;
      bottom: 35px;
      left: 0;
      right: 0;
      color: #63738e;
      font-size: 10px;
      letter-spacing: 3px;
    }

    .section {
      max-width: 1180px;
      margin: auto;
      padding: 90px 22px;
    }

    .section-heading {
      text-align: center;
      margin-bottom: 42px;
    }

    .section-heading small {
      color: var(--cyan);
      font-size: 10px;
      letter-spacing: 3px;
    }

    .section-heading h2 {
      font-family: Orbitron, sans-serif;
      font-size: clamp(24px, 5vw, 38px);
      margin-top: 13px;
    }

    .section-heading p {
      color: var(--muted);
      font-size: 13px;
      line-height: 1.7;
      max-width: 550px;
      margin: 13px auto 0;
    }

    .cards {
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 18px;
    }

    .card {
      min-height: 250px;
      padding: 28px;
      border: 1px solid var(--border);
      border-radius: 13px;
      background: linear-gradient(145deg, rgba(15,27,52,.94), rgba(7,12,28,.94));
      position: relative;
      overflow: hidden;
      transition: .3s;
    }

    .card:before {
      content: "";
      position: absolute;
      width: 140px;
      height: 140px;
      right: -70px;
      top: -70px;
      background: var(--blue);
      opacity: .09;
      filter: blur(45px);
    }

    .card:hover {
      transform: translateY(-7px);
      border-color: rgba(0,229,255,.65);
      box-shadow: 0 12px 35px rgba(0,100,255,.1);
    }

    .card-icon {
      font-size: 31px;
      margin-bottom: 23px;
    }

    .card h3 {
      font-family: Orbitron, sans-serif;
      font-size: 17px;
      margin-bottom: 12px;
    }

    .card p {
      color: var(--muted);
      font-size: 12px;
      line-height: 1.8;
      min-height: 65px;
    }

    .card-link {
      display: inline-block;
      margin-top: 20px;
      color: var(--cyan);
      font-size: 11px;
      font-weight: 800;
      letter-spacing: 1px;
    }

    .about-box {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 35px;
      align-items: center;
      padding: 38px;
      border: 1px solid var(--border);
      border-radius: 15px;
      background: rgba(9,17,37,.8);
    }

    .about-visual {
      min-height: 250px;
      border: 1px solid rgba(0,170,255,.25);
      border-radius: 12px;
      display: grid;
      place-items: center;
      background:
        radial-gradient(circle, rgba(0,170,255,.2), transparent 60%),
        #070d20;
      font-family: Orbitron, sans-serif;
      font-size: clamp(25px, 5vw, 43px);
      font-weight: 800;
      color: var(--blue);
      text-shadow: 0 0 25px var(--blue);
      text-align: center;
    }

    .about-copy h2 {
      font-family: Orbitron, sans-serif;
      font-size: 25px;
      margin-bottom: 18px;
    }

    .about-copy p {
      color: var(--muted);
      font-size: 13px;
      line-height: 1.9;
      margin-bottom: 20px;
    }

    .contact {
      text-align: center;
      padding: 70px 20px;
      border: 1px solid var(--border);
      border-radius: 15px;
      background: radial-gradient(ellipse at center, rgba(0,100,255,.13), transparent 70%);
    }

    .contact h2 {
      font-family: Orbitron, sans-serif;
      font-size: clamp(23px, 5vw, 37px);
      margin-bottom: 14px;
    }

    .contact p {
      color: var(--muted);
      font-size: 13px;
      margin-bottom: 25px;
    }

    footer {
      border-top: 1px solid var(--border);
      padding: 28px 20px;
      text-align: center;
      color: #71809a;
      font-size: 11px;
      line-height: 2;
    }

    footer strong { color: var(--blue); }

    .reveal {
      opacity: 0;
      transform: translateY(22px);
      transition: opacity .7s ease, transform .7s ease;
    }

    .reveal.visible {
      opacity: 1;
      transform: translateY(0);
    }

    @media (max-width: 760px) {
      .nav-inner { padding: 14px 17px; }
      .brand { font-size: 12px; }
      .menu-btn { display: block; }

      .nav-links {
        display: none;
        position: absolute;
        top: 57px;
        left: 0;
        right: 0;
        padding: 20px;
        background: #080e20;
        border-bottom: 1px solid var(--border);
        flex-direction: column;
        align-items: flex-start;
      }

      .nav-links.open { display: flex; }
      .hero { min-height: 690px; padding-top: 145px; }
      .cards { grid-template-columns: 1fr; }
      .about-box { grid-template-columns: 1fr; padding: 22px; }
      .section { padding: 70px 18px; }
    }

    @media (prefers-reduced-motion: reduce) {
      *, *:before, *:after {
        scroll-behavior: auto !important;
        transition-duration: .01ms !important;
        animation-duration: .01ms !important;
      }
    }
  </style>
</head>

<body>
  <div class="grid-bg"></div>

  <header class="navbar">
    <div class="nav-inner">
      <a class="brand" href="#home">PETER <span>XEE</span></a>

      <button class="menu-btn" id="menuBtn"
              aria-label="Open navigation" aria-expanded="false">☰</button>

      <nav class="nav-links" id="navLinks">
        <a href="#home">HOME</a>
        <a href="#universe">UNIVERSE</a>
        <a href="#about">ABOUT</a>
        <a href="#contact">CONTACT</a>
      </nav>
    </div>
  </header>

  <main>
    <section class="hero" id="home">
      <div class="hero-content reveal">
        <div class="eyebrow">WELCOME TO THE FUTURE</div>

        <h1>
          PETER XEE
          <span>UNIVERSE</span>
        </h1>

        <p>
          A digital world where creativity meets technology.
          Discover experimental games, AI creations, digital tools
          and ideas built beyond the ordinary.
        </p>

        <div class="actions">
          <a class="btn btn-primary" href="#universe">EXPLORE UNIVERSE</a>
          <a class="btn btn-outline" href="#about">MEET THE CREATOR</a>
        </div>
      </div>

      <div class="scroll-note">SCROLL TO EXPLORE ↓</div>
    </section>

    <section class="section" id="universe">
      <div class="section-heading reveal">
        <small>EXPLORE THE ECOSYSTEM</small>
        <h2>ENTER MY UNIVERSE</h2>
        <p>
          Three spaces. Unlimited ideas. One universe built for
          creativity, technology and entertainment.
        </p>
      </div>

      <div class="cards">
        <article class="card reveal">
          <div class="card-icon">🌆</div>
          <h3>XEE CITY</h3>
          <p>
            Discover the gaming world of PETER XEE.
            A home for original games and interactive experiences.
          </p>
          <a class="card-link" href="#coming-soon">COMING SOON ↗</a>
        </article>

        <article class="card reveal">
          <div class="card-icon">🤖</div>
          <h3>AI LAB</h3>
          <p>
            Explore artificial intelligence experiments,
            creative tools and unusual digital concepts.
          </p>
          <a class="card-link" href="#coming-soon">COMING SOON ↗</a>
        </article>

        <article class="card reveal">
          <div class="card-icon">⚡</div>
          <h3>APP VAULT</h3>
          <p>
            A growing collection of apps, useful tools
            and futuristic projects.
          </p>
          <a class="card-link" href="#coming-soon">COMING SOON ↗</a>
        </article>
      </div>
    </section>

    <section class="section" id="about">
      <div class="about-box reveal">
        <div class="about-visual">PETER<br>XEE</div>

        <div class="about-copy">
          <h2>THE CREATOR BEHIND THE VISION</h2>
          <p>
            PETER XEE is a creative technology project focused on
            building original digital experiences. From experimental
            ideas to games and AI-powered creations, this universe is
            where imagination gets room to grow.
          </p>
          <p>
            The mission is simple: create something different,
            keep learning and make the impossible visual.
          </p>
          <a class="btn btn-primary"
             href="https://www.instagram.com/peter_xee/"
             target="_blank" rel="noopener noreferrer">
            FOLLOW THE JOURNEY
          </a>
        </div>
      </div>
    </section>

    <section class="section" id="coming-soon">
      <div class="contact reveal" id="contact">
        <h2>THE UNIVERSE IS EXPANDING</h2>
        <p>
          New creations are on the way. Stay connected
          and follow the journey.
        </p>
        <a class="btn btn-primary"
           href="https://www.instagram.com/peter_xee/"
           target="_blank" rel="noopener noreferrer">
          CONNECT WITH PETER XEE
        </a>
      </div>
    </section>
  </main>

  <footer>
    <strong>PETER XEE UNIVERSE</strong><br>
    IMPOSSIBLE VISUALS · BUILT WITH CREATIVITY<br>
    © <span id="year"></span> PETER XEE. ALL RIGHTS RESERVED.
  </footer>

  <script>
    const menuBtn = document.getElementById("menuBtn");
    const navLinks = document.getElementById("navLinks");

    menuBtn.addEventListener("click", () => {
      const isOpen = navLinks.classList.toggle("open");
      menuBtn.setAttribute("aria-expanded", String(isOpen));
      menuBtn.textContent = isOpen ? "✕" : "☰";
    });

    document.querySelectorAll(".nav-links a").forEach(link => {
      link.addEventListener("click", () => {
        navLinks.classList.remove("open");
        menuBtn.setAttribute("aria-expanded", "false");
        menuBtn.textContent = "☰";
      });
    });

    document.getElementById("year").textContent =
      new Date().getFullYear();

    const observer = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add("visible");
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.12 });

    document.querySelectorAll(".reveal").forEach(element => {
      observer.observe(element);
    });
  </script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(PAGE)

@app.route("/health")
def health():
    return jsonify({"status": "ok", "project": "PETER XEE UNIVERSE"})

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
