---
layout: content
title: School guidance and downloads
back_label: "School guidance and downloads"
section: guidance
library_page: true
page_icon: guide-folder
parent_url: /guidance/
parent_label: Guidance and resources
description: The school’s Research Handbook and the documents that help you plan a research project at Five Acre Wood.
---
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
