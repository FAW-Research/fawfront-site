---
layout: content
title: Research evidence tree
back_label: "Research evidence tree"
section: guidance
library_page: true
page_icon: garden-grown
parent_url: /guidance/
parent_label: Guidance and resources
description: Trusted sources of education research, SEND and inclusion guidance, professional learning and research journals, chosen to help staff find and use evidence.
---
<section markdown="0" class="evidence-section" aria-labelledby="research-evidence">
  <h2 id="research-evidence" tabindex="-1">Choose a branch</h2>
  <p>Each branch opens a collection. The notebook at the roots opens the research journals. You can also select any of the labels below the tree.</p>
  {% include evidence-tree.html %}
  <p class="reading-motto" id="reading-motto" tabindex="-1">
    <span class="motto-sprig" aria-hidden="true"><svg viewBox="-12 -11 35 30" focusable="false"><use href="#little-sprig"/></svg></span>
    <span class="reading-motto-lead">When reading a study, ask</span>
    <span class="reading-motto-question">“Who took part, what mattered to them, and how closely does that match <strong>our pupils and their priorities</strong>?”</span>
  </p>
  <div class="evidence-categories">
    {% for category in site.data.evidence.categories %}
      {% include evidence-category.html %}
    {% endfor %}
  </div>
</section>
