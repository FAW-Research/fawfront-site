# The FAWfront website

This is the working source for the Five Acre Wood School Research Unit website.

The site is live at https://faw-research.org.uk. For an everyday update, start with the [staff and AI maintenance guide](AGENTS.md). It maps tasks to files, lists the decisions the Unit has settled and includes the checks to run before merging a change on GitHub.

## Preview locally

Run `bundle install`, then `bundle exec jekyll serve`, and open the local address shown in the terminal. Run `python3 _checks/check_site.py _site` after a build. The preview banner and search-engine exclusion are controlled by `preview` in `_data/research.yml`, which is `false` on the live site.

## Maintain the content

- Edit page wording in the Markdown file in each page folder. The homepage layout is in `index.html`. A link to another website opens in a new tab: write it as `[link text{% include new-tab.html %}](https://example.org/){:target="_blank" rel="noopener"}`. The research tree, footer and other-site tiles already do this.
- Update the shared email, Microsoft Forms response links, the `other_sites` list and approved download paths in `_data/research.yml`. The two project pathways share the decision and follow-up sections in `_includes/project-decision.html` and `_includes/project-follow-up.html`. Adding an approved amendment, incident or closure response URL enables the corresponding Microsoft Forms link on both pathways. Use `external_upload_url` for a tested, school-approved external document upload link. When this field is empty the external page directs supporting documents to the shared mailbox. The Research Unit sends the Part 2 link to external applicants if FAW agrees in principle after reviewing Part 1 and the supporting documents. Wherever a page shows the email address, use `{% include email-address.html %}`: it prints the address as text with a **Copy address** button. The site has no email (`mailto:`) links and one **Contact us** block, at `/about/#contact`. The handbook has a stable path, `/assets/research-handbook.pdf`. Replace this PDF and update `handbook_version` when a new edition is approved. Recheck its accessibility and update the handbook entry in `accessibility/index.md`.
- Maintain the charter introduction in `charter/index.md` and the three approved sections in `_includes/charter/`. Each branch opens its own reading page. Printing the charter tree includes all three sections from the same source.
- Edit the team profiles and student placement invitation in `about/index.md`. Each person is one `{% include team-member.html ... %}` line with `initials`, `name`, `role`, `bio` and an optional `portrait`. To add a colleague, copy a line and edit it. To add a headshot, open `assets/` in GitHub, choose **Add file → Upload files**, upload a roughly square JPG with the face near the centre (for example `firstname-lastname.jpg`), commit it, and set `portrait` to its path. Without a portrait the site displays the person's initials. Each profile works independently.
- **Research governance** has an overview page and one page per group: `research-governance/ethics-committee/` and `research-governance/advisory-group/`. Their members come from `_data/governance.yml`, which explains the format in its comments. An empty list (`[]`) shows "members will be added in due course". Do not name members on the site until the Unit agrees.
- A page that sits under another sets `parent_url` and `parent_label` in its settings, so its back link names the parent page when a visitor arrives directly. When the visitor came from another page on the site, the back link names that page instead, using its `back_label` or title.
- The five stages in `_includes/pathway-nav.html` link to the relevant panel on each research page. Keep these fragment IDs stable so existing bookmarks and shared stage links still work. Printing a pathway includes all five panels.
- The Guidance page (`guidance/index.md`) only introduces two pages: **School guidance and downloads** (`guidance/school-documents/index.md`) and the **Research evidence tree** (`guidance/research-evidence/index.md`). School guidance and downloads shows the research strategy as **Under preparation**. To publish it, upload the approved PDF to `assets/` and set `research_strategy` in `_data/research.yml` to its path, such as `/assets/research-strategy.pdf`. The same card will then link to the document.
- Edit the research tree directory in `_data/evidence.yml`. To add a resource, copy an entry under its category and update its title, URL, description and place. Record the public, university or nonprofit provider in `publisher_source`. Use `uk` for UK resources and `international` for a global resource. The notebook opens the `research-journals` list. Link each journal title directly to its official journal homepage and identify the publisher or society in `source`. Keep the category IDs stable for links to each collection. The Charter links to the same tree. Once a year, check that each link still reaches the resource described.
- Edit the route chooser in `choose-a-route/index.md`. Use the school governance guide when updating which route applies to a staff qualification, joint project or external study.
- To review `pupils-and-families/index.md` with pupils and families, let them explore it using their usual communication support. Ask them to show how they would say “stop”, find out what a project learned and suggest a question. Invite their own wording and picture choices, then try the revised page together.
- **Our work and impact** lists published entries automatically, newest first. It is always in the header. Until the first entry is published, the page says the work is coming soon and lists the sections to come.
- Keep working governance documents and completed applications in school systems. This repository is intended to hold material cleared for the public site.

## Where the site is published

GitHub Pages builds the site from the `main` branch (root folder) of FAW-Research/fawfront-site and serves it at https://faw-research.org.uk with HTTPS enforced. `_config.yml` sets `url` to that address and leaves `baseurl` empty. The `CNAME` file holds the domain, which is registered at IONOS. Each merge into `main` rebuilds the site within a few minutes. The layout adds a version number to the CSS and JavaScript links on every build, so visitors' browsers fetch the new styles. Agree any change to Pages settings, DNS or the `CNAME` file with the Research Unit first. [GitHub's instructions for publishing from a branch](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

## Add news, posters, papers and presentations

1. Upload a public PDF to `assets/`, or use a school-approved public file host. A paper or poster needs only one PDF for viewing and downloading. For PowerPoint, export a readable PDF for visitors and use the original deck as the PowerPoint download. A provider’s public web viewer can also serve as the viewing link.
2. In GitHub choose **Add file → Create new file**. Give it a name such as `_work/project-update.md`. Copy the example below and replace the example text, date and file references. Use simple lowercase filenames with hyphens. Commit the file. The site builds its entry page and adds it to the index.
3. Keep only the fields that apply. Use `resources` for one or more files. A news item can have just text. Choose `Project update`, `Poster`, `Paper` or `Presentation` as the kind. For several types, list the relevant section IDs as in the example. Use `impact` when you can explain what changed and how you know. This also lists the item under **Impact in school**. Sections appear with their first item. In the main text, give an accessible account of the findings and their limitations, even when you also share a visual poster.

```yaml
---
title: "Your project title"
date: 2026-12-11
kind: "Project update"
sections: [news, posters, presentations]
summary: "A one-sentence description for the index."
impact: "An observed change and the evidence behind it."
resources:
  - title: "Conference poster"
    pdf: /assets/project-poster.pdf
  - title: "Conference presentation"
    pdf: /assets/project-slides.pdf
    slides: /assets/project-slides.pptx
---
Write the public update here.
```

For an externally hosted file, enter its full HTTPS URL. Use `view_url` for a public viewer or publisher page, `pdf` for a PDF, `pdf_download` if the provider has a separate direct PDF download, and `slides` for a direct PowerPoint download. A publisher-only item can have just a title and `view_url`. Check external view and download links in a signed-out browser. On School guidance and downloads, `handbook_download`, `research_strategy_download` and `consent_guidance_download` provide the same optional direct-download override.

The section IDs are `news`, `posters`, `papers` and `presentations`. Edit their order, labels and icons in `_data/work_sections.yml`. For a quick test, open one item from each intended section and confirm it reaches the same entry and files.

### Offline review copy

Build from the repository root with `bundle exec jekyll build --baseurl ""`. With Python, PyMuPDF and Pillow installed, run `python3 _checks/make_preview.py _site ../fawfront-preview.html`. Run `python3 _checks/check_preview.py _site ../fawfront-preview.html` to verify the reading links, page counts and download bytes. Share the resulting HTML for review. It includes a same-tab reader and the original download for local PDFs. The generated page images live only in the offline HTML.

### Storage

Use the repository for the site and smaller, approved public files. For large or frequently revised slide decks, keep the files on a school-approved public host and update the links in the entry. Store each file once. Older committed versions also occupy Git history.

GitHub’s browser uploader allows 25 MiB per file and up to 100 files in one upload. Regular Git blocks files over 100 MiB. A published GitHub Pages site has a 1 GB limit, and Pages recommends keeping its source repository within 1 GB. Recheck the current limits when planning a large collection. [File uploads](https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository) · [Repository file limits](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github) · [Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)

## Privacy and accessibility checks

- Rehearse the full external route with a test project and a tester from an outside university or work account. Use a sample document and a recognisable test project title. Check that the Unit can match the Part 1 response with the documents in the school inbox or upload folder, then issue the private Part 2 link only after the in-principle review. Follow the project reference from Part 2 to Part 3. Confirm that the lead’s dated acceptance, any required supervisor’s own acceptance, the approver’s decision and the authorised start date can all be distinguished in the school record.
- For external Part 3, check what identifies the account that confirmed acceptance. Microsoft’s **Anyone can respond** setting leaves respondent identity unrecorded automatically. A typed name or email field alone cannot verify the submitting account. If the form uses this setting, agree and test a separate confirmation method, such as a reply confirming acceptance from the lead’s institutional mailbox, matched to the project and its final arrangements. Include the chosen instructions when sending the private Part 3 form. [Microsoft Forms respondent settings](https://support.microsoft.com/en-gb/forms/set-up-your-survey-so-names-aren-t-recorded-when-collecting-responses)
- Restrict staff access to research applications, supporting documents and project governance records to members of the Research Unit and the school’s Senior Leadership Team who need access for their role. Before opening applications, verify who can read Microsoft Forms responses, linked response workbooks, the research mailbox and folders containing uploads or review records. Test that an applicant can submit materials without being able to view another applicant’s records.
- Review `privacy/index.md` with the school’s data protection lead. Confirm who controls the data, DPO contact, purposes and lawful bases, recipients and processors, any transfers and safeguards, retention, applicable rights and complaint routes for research applications, supporting files, enquiries and hosting logs. Check the actual hosting and Microsoft 365 settings. Publish the approved wording and link to it in each Microsoft Form and at the upload point, including privately issued Part 2 links. A public information sheet for people applying to the school and a study-specific participant notice serve different audiences. [School data protection notices](https://www.fiveacrewood.co.uk/general-data-protection-regulation-gdpr/) · [ICO guidance on privacy information](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/individual-rights/the-right-to-be-informed/)
- Test the complete routes with keyboard, screen reader, zoom and mobile reflow, including the charter branches, live Microsoft Forms, the upload service and downloadable documents. Export tagged PDFs from accessible originals with headings, reading order and text alternatives. Record the testing scope, date, method, findings, fixes and timescales. Complete `accessibility/index.md` using the GOV.UK model, including compliance status, contact and enforcement details, preparation and review dates. Review after substantial changes and at least annually. [GOV.UK model statement](https://www.gov.uk/guidance/model-accessibility-statement)
- The site sets no cookies and uses no analytics. Review the privacy wording before adding analytics, embeds, a new upload service or a new file host.
