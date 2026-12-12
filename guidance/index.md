---
layout: content
back_label: "Guidance and resources"
title: Guidance and research resources
section: guidance
library_page: true
description: Start with the school’s Research Handbook and guidance for planning a project. Further down, the research evidence tree links to education research, SEND and inclusion resources, professional learning and journals.
---
<nav markdown="0" class="guide-tiles" aria-label="On this page">
  <a class="guide-tile guide-tile-school" href="#school-guidance"><svg class="guide-tile-art" viewBox="0 0 72 54" aria-hidden="true" focusable="false"><use href="#guide-folder"/></svg><span class="guide-tile-text"><strong>School guidance and downloads</strong><small>The Research Handbook and documents for planning a project</small></span></a>
  <a class="guide-tile guide-tile-tree" href="#research-evidence"><svg class="guide-tile-art" viewBox="0 0 72 54" aria-hidden="true" focusable="false"><use href="#garden-grown"/></svg><span class="guide-tile-text"><strong>Research evidence tree</strong><small>Education research, SEND and inclusion, professional learning and journals</small></span></a>
</nav>
<h2 class="illustrated-heading" id="school-guidance" tabindex="-1">{% include spot.html name="guide-folder" %}School guidance and downloads</h2>
<section markdown="0" class="guidance-resources" aria-labelledby="school-guidance">
  {% if site.data.research.handbook %}
  <div class="resource-card handbook-feature">
    <a class="handbook-cover" href="{{ site.data.research.handbook | relative_url | escape }}" data-pdf-title="Research Handbook" target="_blank" rel="noopener" aria-label="View the Research Handbook as a PDF (opens in a new tab)">{% include spot.html name="garden-grown" %}</a>
    <div><strong>Research Handbook</strong><small>Version {{ site.data.research.handbook_version }} · School guidance on responsibilities, project review, participation and sharing findings.</small>
      {% include document-actions.html title="Research Handbook" pdf=site.data.research.handbook pdf_download=site.data.research.handbook_download version=site.data.research.handbook_version %}
    </div>
  </div>
  {% endif %}
  <div class="resource-card guidance-feature strategy-resource">
    <img class="strategy-art" src="{{ '/assets/research-strategy-map.webp' | relative_url }}" width="432" height="288" alt="">
    {% if site.data.research.research_strategy %}
    <div><strong>Research Strategy</strong><small>The school’s priorities for research and innovation.</small>
      {% include document-actions.html title="Research Strategy" pdf=site.data.research.research_strategy pdf_download=site.data.research.research_strategy_download %}
    </div>
    {% else %}
    <div><strong>Research Strategy</strong><small>We are preparing a study to develop the strategy with pupils, families and staff. <a href="{{ '/about/' | relative_url }}#our-aims">Read about our aims</a>.</small><em>Under preparation</em></div>
    {% endif %}
  </div>
  {% if site.data.research.consent_guidance %}
  <div class="resource-card charter-feature">
    {% include spot.html name="voices" %}
    <div><strong>Consent, assent and dissent</strong><small>Guidance for making research participation accessible and voluntary.</small>
      {% include document-actions.html title="Consent, assent and dissent guidance" pdf=site.data.research.consent_guidance pdf_download=site.data.research.consent_guidance_download %}
    </div>
  </div>
  {% endif %}
</section>

<section markdown="0" class="evidence-section" aria-labelledby="research-evidence">
  <h2 id="research-evidence" tabindex="-1">Research evidence tree</h2>
  <p>Choose a branch to explore a collection. The notebook at the roots opens the research journals. You can also select any of the labels below the tree.</p>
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
