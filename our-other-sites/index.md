---
layout: content
title: Our other sites
back_label: Our other sites
section: others
motto: One wood, many trees.
description: The FAWfront is one branch of Five Acre Wood School. Visit the school’s other websites to find out more.
---
<ul markdown="0" class="site-tiles" role="list">
  {% for other in site.data.research.other_sites %}
  <li>
    <a class="site-tile" href="{{ other.url | escape }}" target="_blank" rel="noopener">
      <svg class="site-tile-art" viewBox="0 0 72 54" aria-hidden="true" focusable="false"><use href="#{{ other.icon }}"/></svg>
      <span class="site-tile-text">
        <strong>{{ other.name }}<span class="visually-hidden"> (opens in a new tab)</span></strong>
        <em>{{ other.tagline }}</em>
        <small>{{ other.summary }}</small>
        <b class="site-tile-cta" aria-hidden="true">Visit site {% include arrow.html dir="up-right" %}</b>
      </span>
    </a>
  </li>
  {% endfor %}
</ul>
