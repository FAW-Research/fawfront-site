---
layout: content
title: External researchers
section: external
pathway: true
motto: Good research branches out.
description: Apply to carry out an externally led research project at Five Acre Wood School.
---
<div class="stage-intro" markdown="block">

<h2 class="illustrated-heading">{% include spot.html name="review-glass" %}Before you apply</h2>

This pathway is for externally led research, including university-led student projects. Obtain the required external ethics approval before applying. If leadership is shared or you are unsure which route applies to an evaluation, [check which research route to use]({{ '/choose-a-route/' | relative_url }}).

</div>

<section class="stage-panel" id="part-1" tabindex="-1" aria-labelledby="part-1-heading" markdown="block">

<h2 id="part-1-heading" class="illustrated-heading">{% include spot.html name="garden-seedling" %}Step 1 · Complete the Part 1 application form</h2>

Complete **Part 1 of the External Research and Collaboration Form** in Microsoft Forms and select **Submit** at the end. The Research Unit also needs these supporting documents to review your application.

- External ethics approval letter and current approved research protocol
- Participant information sheets or letters
- Consent and assent materials and accessible participant materials, where applicable
- Participant complaints and feedback information, if it is not already included

{% include form-action.html url=site.data.research.external_part_1 label="Part 1 application form" action="Complete Part 1 online" %}

{% if site.data.research.external_upload_url %}
<p><a class="document-action" href="{{ site.data.research.external_upload_url | escape }}">Upload your Part 1 supporting documents <span aria-hidden="true">{% include arrow.html dir="up-right" %}</span></a></p>
<p>When identifying your documents, use the same project title and lead applicant’s name as in Part 1. Include your FAW ID if one has been issued.</p>
{% else %}
<p>Email your supporting documents to <a href="mailto:{{ site.data.research.email }}">{{ site.data.research.email }}</a>.</p>
<p><a class="email-guide-link" href="#project-email">
  <span><strong>Read the project email checklist</strong><small>See “Contact the Research Unit” <span class="contact-right">on the right</span><span class="contact-below">below</span>.</small></span>
  {% include spot.html name="contact-branch" %}
</a></p>
{% endif %}
{% unless site.data.research.external_part_1 %}<p><a href="{{ '/privacy/' | relative_url }}">How the Research Unit uses your application and documents</a></p>{% endunless %}

</section>

<section class="stage-panel" id="part-2" tabindex="-1" aria-labelledby="part-2-heading" markdown="block">

<h2 id="part-2-heading" class="illustrated-heading">{% include spot.html name="garden-sapling" %}Step 2 · Complete Part 2 when FAW sends the link</h2>

The Research Unit reviews your Part 1 responses and supporting documents. If FAW agrees in principle to support the project, **we’ll send you a link to the Part 2 form**. In the form, describe which data you need, who can access them and how you will share the findings with participants and the school. Submit your responses when you have finished.

Wait for FAW’s signed approval in Step 3. You can begin project activity on or after the start date recorded in that decision.

</section>
