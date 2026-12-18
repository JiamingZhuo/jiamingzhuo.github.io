---
permalink: /
title: ""
excerpt: ""
author_profile: false
redirect_from: 
  - /about/
  - /about.html
---

<div class="about-hero">
  <div class="about-identity">
    <img src="/images/my_pic.png" alt="Jiaming Zhuo" />
    <strong>Jiaming Zhuo<br />禚佳明</strong>
    <span class="profile-university">Qingdao University</span>
    <div class="profile-links" aria-label="Contact links">
      <a aria-label="Email" title="Email" href="mailto:jiaming.zhuo@outlook.com"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M2 4h20v16H2zm2 2 8 6 8-6zm16 12V8l-8 6-8-6v10z"/></svg></a>
      <a aria-label="Google Scholar" title="Google Scholar" href="https://scholar.google.com/citations?user=tXfte3UAAAAJ&amp;hl=zh-CN"><svg viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12 1 0 10l12 9 12-9z M5 15v4c4 5 10 5 14 0v-4l-7 5z"/></svg></a>
    </div>
    <a class="profile-location" href="https://www.google.com/maps/search/?api=1&amp;query=Qingdao%2C%20China">Qingdao, China</a>
  </div>
  <div class="about-summary">
    <h1 id="about-me">About <span class="section-emoji" aria-hidden="true">👋</span></h1>
    <p>I am a Associate Research Fellow in the College of Computer Science and Technology at Qingdao University, where I was selected for the university’s Qinglan Talent Program.</p>
    <p class="doctoral-background">I received my Ph.D. from the School of Artificial Intelligence at Hebei University of Technology, supervised by Prof. <a href="https://yangliang.github.io/">Liang Yang (杨亮)</a>. During my doctoral studies, I was a visiting Ph.D. student at the Institute of High Performance Computing (IHPC), A*STAR, Singapore, advised by Principal Scientist <a href="https://hzfu.github.io/">Huazhu Fu (付华柱)</a>.</p>
    <p class="collaboration-note">I welcome research collaborations and seek <strong>self-motivated</strong> students with <strong>strong mathematical and English skills</strong>. Feel free to reach out.</p>

<div class="research-block"><h2>Research Themes</h2>
<div class="research-keywords">
  <span>Graph Machine Learning</span><span>AI for Science</span>
</div>
</div>
</div>
</div>

<!-- ASCII portrait experiment removed from the page.
<pre>       .-''''-.
     .'  .--.  '.
    /   /    \   \
   |   |  ◕  ◕ |   |
   |   |   ▿   |   |
    \   \ '--' /  /
     '._'----'_.`
       JIAMING</pre>
<span>an ASCII signature for the page</span>
-->

<h1 id="publications">Publications <span class="section-emoji" aria-hidden="true">📄</span></h1>
<p class="publication-note"><sup>†</sup> Corresponding author</p>
<div class="publication-stats"><span class="stat-first"><strong>8</strong> First-author papers</span><span class="stat-corresponding"><strong>6</strong> Corresponding-author papers</span><a class="stat-citations" href="https://scholar.google.com/citations?user=tXfte3UAAAAJ&amp;hl=en"><strong id="total_cit">—</strong> Google Scholar citations</a></div>
{% assign groups = site.data.publications | group_by: "year" %}
{% for group in groups %}
<h2 class="publication-year">{{ group.name }}</h2>
<div class="publication-list">
{% for paper in group.items %}
<article class="publication">
  <div class="publication-venue venue-{{ paper.venue | downcase }}"><img src="{{ '/images/venues/' | append: paper.logo | relative_url }}" alt="{{ paper.venue }}" loading="lazy" width="88" height="64" /><span>{{ paper.venue }} {{ paper.year }}</span>{% if paper.distinction != '' %}<span class="publication-distinction distinction-{{ paper.distinction | downcase }}">{{ paper.distinction }}</span>{% endif %}</div>
  <div class="publication-details">
    <h3>{% if paper.url != '' %}<a href="{{ paper.url }}">{{ paper.title }}</a>{% else %}{{ paper.title }}{% endif %}</h3>
    {% assign displayed_authors = paper.authors | replace: '<sup>*</sup>', '' %}
    <p class="publication-authors {{ paper.role }}">{% assign author_list = displayed_authors | split: ", " %}{% for author in author_list %}<span class="publication-author">{{ author }}</span>{% unless forloop.last %}, {% endunless %}{% endfor %}</p>
  </div>
</article>
{% endfor %}
</div>
{% endfor %}

<h1 id="honors">Honors &amp; Awards <span class="section-emoji" aria-hidden="true">🏅</span></h1>

<h3 class="subsection-label">Selected Honors</h3>

- CAST special talent cultivation project for PhD students, 2025
- Top 10 Academic Stars Award, Hebei University of Technology, 2024.
- Academic Stars Award, School of Artificial Intelligence, Hebei University of Technology, 2024.
- National Scholarship, 2025
- Notable Reviewers, ICLR, 2025.

<h1 id="service">Academic Service <span class="section-emoji" aria-hidden="true">🤝</span></h1>

<h3 class="subsection-label">Conference Reviewing &amp; Program Committees</h3>

<p class="service-summary"><strong>ICLR</strong>, 2025–2026; <strong>NeurIPS</strong>, 2024–2026; <strong>ICML</strong>, 2024–2026; <strong>CVPR</strong>, 2025–2026; <strong>ECCV</strong>, 2025–2026; <strong>WWW</strong>, 2025–2026; <strong>AAAI</strong>, 2026; <strong>ACM MM</strong>, 2025.</p>

<h3 class="subsection-label">Journal Reviewing</h3>

<p class="service-summary"><strong>IEEE TNNLS</strong>; <strong>IEEE TMM</strong>.</p>

<h1 id="visitors">Visitors <span class="section-emoji" aria-hidden="true">🌍</span></h1>

<div class="visitor-widget">
  <script type="text/javascript" id="mmvst_globe" src="https://mapmyvisitors.com/globe.js?d=79Ykf6c1KBVosrhqAnx35_DWHeARfoScXGzx_hMUjqY"></script>
</div>
