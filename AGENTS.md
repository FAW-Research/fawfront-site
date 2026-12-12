# Maintaining The FAWfront website

This is the working guide for Five Acre Wood School’s Research Unit and anyone using AI to edit its website. Keep this file beside `_config.yml` and `index.html` in the root of the GitHub repository. Staff can read it on GitHub. Codex reads repository instructions from this file. When using another AI, attach it or ask the tool to open it before editing.

[Copy the AI prompt](#a-prompt-to-give-an-ai-editor) · [Find the right file](#where-to-make-a-change) · [Check a change](#checks-before-merging) · [Recover a version](#publishing-and-recovering-a-change)

**Handover on 11 December 2026.** This version is a design preview. The public Microsoft Forms and upload fields are empty, the research strategy is under preparation, and the privacy and accessibility notices are drafts. The current handbook is version 1.2. Its PDF (restyled on 12 December 2026, same wording) is tagged, with bookmarks, British English language and alt text for Figure 1. The editable Word source is kept outside the repository. Check the latest repository values and the school’s approvals when picking up any of these items.

## Make one update on GitHub

1. **Start from the current files.** Open the school’s `FAW-Research/fawfront-site` repository. Use its latest publishing branch as your starting point. An older ZIP or downloaded preview can be useful for comparison, but can miss changes a colleague has made.
2. **Work on a branch.** Use the branch selector to create a short-lived branch for the update. Open the file from the table below and select the pencil to edit it, or choose **Add file → Upload files** for an image or PDF. Commit related edits to that branch. A commit saves a version you can return to.
3. **Open a pull request.** A pull request lets a colleague see exactly what would change. In **Files changed**, check the wording, URLs and list of files. GitHub’s Markdown preview shows document formatting. Use a preview built from that branch to try the actual website.
4. **Check the affected journeys.** Use the checks below. For a form or download, try it as the intended visitor. A school employee’s signed-in session can conceal an external access problem.
5. **Publish the reviewed change.** When the team is ready, merge the pull request into the publishing branch. Once Pages is configured, check the deployment in **Actions**, open the published address from **Settings → Pages**, and repeat the affected journey. Keep the pull request link as the record of the change.

## A prompt to give an AI editor

> Read the repository’s AGENTS.md and the current source. The change I want is [describe the outcome]. Use [approved text, files or links]. Work on a branch and keep the changes limited to this request. Reuse the site’s existing data, templates and artwork. Preserve the research pathways, public/private form boundaries, keyboard navigation and published links. Build the site and run the relevant checks in this guide. Show me the files changed, the preview or page to review, the checks you actually ran and anything I still need to verify. Leave the merge and publication for our review unless I explicitly request them.

If the task changes a core feature intentionally, describe the new behaviour and adjust its check alongside it. For a routine content edit, keep the existing design and dependencies. If approved wording, a live URL or a decision is missing, keep its existing status and identify the specific item for the Unit. Use fictitious project details for rehearsals.

## Where to make a change

| What needs updating | File or folder |
| --- | --- |
| Homepage wording, trees, research hub and the two illustrated guides | `index.html`. The shared header and footer are in `_layouts/default.html`. |
| Team, portraits, aims and placements | `about/index.md`. Replace `assets/thanos-vostanis.jpg` or `assets/anthony-cox.jpg` with an approved, approximately square JPG. A missing portrait falls back to initials. |
| Who should apply and guidance for pupils and families | `choose-a-route/index.md` and `pupils-and-families/index.md`. Keep the audience headings and their links. |
| Application guidance | `external-researchers/index.md` and `staff/index.md` contain their own Steps 1 and 2. The ribbon is in `_includes/pathway-nav.html`. Both routes share `_includes/project-decision.html` and `_includes/project-follow-up.html`. |
| Online forms, downloads and contact details | `_data/research.yml`. This supplies the shared mailbox, form links, document paths, handbook version and preview setting. |
| Research Culture Charter | `charter/index.md` holds the introduction and motto. Edit approved branch wording once in `_includes/charter/engage.md`, `conduct.md` or `reflect.md` in that folder. Each branch page and the print version use the same text. |
| Handbook, strategy and evidence directory | `guidance/index.md` displays the school documents. `_data/evidence.yml` supplies resource entries, countries and branch labels. The interactive map and lists use `_includes/evidence-tree.html` and `_includes/evidence-category.html`. |
| News, projects, posters, papers and slides | Create one Markdown file per item in `_work/`. GitHub lets you type the folder name as part of the filename when adding its first entry. `_data/work_sections.yml` defines the sections and their order. Each section lists its published entries newest first. |
| Public notices | `privacy/index.md` and `accessibility/index.md`. Update them when actual data handling, accessibility findings or contact arrangements change. |
| Shared layout and interactions | `_layouts/content.html`, `assets/site.css` and `assets/site.js`. The homepage artwork and its clickable outlines are paired with `_includes/grove-shapes.html`. Changes here can affect several pages. |

Page files start with settings between two lines of `---`. Preserve those lines and the existing `layout`, `section` and pathway settings. In YAML data files, match the surrounding indentation using spaces. Use the existing Liquid `relative_url` pattern for internal page and asset links so they also work at GitHub’s project address.

## Common updates

**Activate a form.** In `_data/research.yml`, use the applicant-facing **Collect responses** link supplied by the Unit. An empty form field displays the site’s pending message. Form editor, collaboration, response-workbook and results links belong in the school’s systems.

| Field | Where it is used |
| --- | --- |
| `external_part_1` | External applicants’ Step 1 application. |
| `external_upload_url` | Separate upload for Step 1 documents. When blank, Step 1 gives instructions for the shared research mailbox. |
| `staff_part_1`, `staff_part_2` | The two forms completed by Five Acre Wood Staff Members. |
| `amendment_form`, `incident_form`, `closure_form` | Shared actions on both pathways during a project and at closure. |

Rehearse an external change using an outside university or work account and a sample document. Match the response and document by project title, lead applicant name and FAW ID if one has been issued. Confirm the applicant cannot browse other submissions. Check response workbooks, uploads and the shared mailbox in Microsoft 365. Within school, access to application and governance records is for Research Unit members and Senior Leadership Team members who need it for their role. Keep applications, identifiable pupil information, internal reviews, credentials and private links out of the public repository and AI prompts.

**Replace a handbook or publish guidance.** Replace the approved PDF at `assets/research-handbook.pdf` to preserve existing links. Update `handbook_version` and the handbook entry on the accessibility page. For the approved strategy, set `research_strategy` to its PDF path or public URL. While blank, it reads **Under preparation**. When the study moves to a new stage, update the wording in `about/index.md` and the strategy card in `guidance/index.md` together. The optional participation guidance uses `consent_guidance`. For documents on another host, the corresponding `*_download` field can supply a separate download link. Open the viewer and download the actual file to check its edition and access.

**Add a directory resource.** In `_data/evidence.yml`, copy an entry under its category and edit `title`, `url`, `description` and `place`. The three organisation collections feature government agencies, university research groups, scholarly societies and verified nonprofits. Check who publishes the specific resource, what evidence supports it and who it is for. Record an official or registry link in `publisher_source`. Leave commercial providers and unverified recommendations out of these organisation collections. Free material or a .org address alone does not establish the operator’s status. Use `uk` for UK resources, including England, and `international` for a global resource. Mention a narrower area in the description when it matters. Keep category IDs stable for bookmarks.

**Add a journal.** Copy a journal in the `research-journals` category. Use its official title, a short description, the individual journal homepage in `url` and the publisher or scholarly society in `source`. Open the link and check the journal title and latest articles. Some full texts require library access. The notebook at the roots opens this list. The three coloured branches and the notebook use the shapes in `_includes/evidence-tree-art.svg` for both the drawing and the clickable areas. Keep the `branch` keys in the directory data aligned with those shapes and their label colours in `assets/site.css`.

**Add a publication or update.** Create a file such as `_work/project-update.md`. Copy the full example in `README.md`. Set its `title`, `date`, `kind` and `summary`, then write the public text below the settings. Use `impact` for an observed change you can substantiate. For a poster or paper, `pdf` supplies both reading and downloading. For slides, supply a readable PDF or public `view_url` alongside the original `slides` download. A publisher page can use `view_url` alone when public redistribution is unavailable. Check permission to share each file. The first published item makes **Our work and impact** appear in live navigation. Preview mode also shows the empty section.

**Where work appears.** Use one source entry and one copy of each file. Set `kind` to `Project update`, `Poster`, `Paper` or `Presentation` for a single category. An entry without a recognised kind appears under **News and project updates**. If a project has several outputs, add an explicit list such as `sections: [news, posters, presentations]`. The other available format key is `papers`. Each listed section then links to the same entry. **Impact in school** appears automatically when an entry has a substantive `impact` statement explaining the observed change and its evidence. Empty sections stay hidden. To introduce a new format, add its stable ID, public title, kind and existing illustration name to `_data/work_sections.yml` and use that ID in the entry. After adding content, check the relevant headings, item links, document views and downloads.

**Keep uploads small.** Optimise images and store each public file once. Use a school-approved public host for large or frequently revised decks and check its links signed out. GitHub’s browser uploader accepts up to 25 MiB per file. The published Pages site has a 1 GB limit, and previous versions of large assets remain in Git history. [GitHub file limits](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github) · [Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)

## Research decisions the website must communicate accurately

- **External projects.** External ethics approval comes first. The Unit reviews Part 1 **and its supporting documents**. Only an in-principle decision triggers the privately issued Part 2 link. Part 3 covers acceptance and the authorised FAW decision. Keep external Part 2 and private Part 3 links out of public navigation and source.
- **Internal projects.** Staff discuss resources with their line manager, then complete Parts 1 and 2. The Unit reviews them together. Route staff dissertations by who leads the project. Direct shared or uncertain leadership to the Unit.
- **Acceptance and starting.** The applicant types their name and date and confirms from their own university, school or work account. Any required supervisor confirms separately. For a form open to anyone, follow the Unit’s agreed account-confirmation route. The applicant’s acceptance and FAW’s signed approval are separate events. Activity starts only after initial or revised approval and once its recorded start date is reached.
- **During and after.** Preserve the distinction between a planned amendment and reporting an incident or deviation. Closure applies when school involvement ends, including projects completed, continuing elsewhere, ended early or registered but never started. Keep findings and accessible participant feedback in the closure guidance.
- **Pupils and families.** Address pupils directly in their own section. Parents and carers can decline without pressure, get accessible information in advance and ask questions before deciding. Explain ongoing assent, respect for dissent and continued teaching and support. The school’s current approved governance documents govern any policy change.

## Checks before merging

For a small edit, run the build and check the affected row below. For changes to navigation, layouts, illustrations, forms or shared code, walk through all relevant rows.

| Try this in the built preview | What should happen |
| --- | --- |
| Hover over a homepage tree or its label, then use Tab and Enter. Repeat on a phone. | External researchers, The FAWfront and Internal research open the matching route in the same order as the header. The hub opens About. The route chooser and family guide each have a separate illustration and destination. |
| Open both application routes and choose each stage. Open a saved stage link and use browser Back. | The correct panel opens for `#part-1`, `#part-2`, `#part-3`, `#during-project` and `#project-closure`. The email checklist link reaches `#project-email` on wide and narrow screens. Printing includes all stages. |
| Select the charter branches, resource branches and journal notebook by picture and label. | Charter branches open their reading pages and return to the tree. Charter print includes all approved sections. Each research tree branch opens its matching collection. Resource entries show their country or International label. Each journal title in the notebook opens its official homepage. |
| Open the family guide and try its two audience links. | Each jumps to the named section. The parent’s right to decline and ask questions is visible before the terms consent, assent and dissent. The About page’s link to suggest a question still works. |
| Open form, PDF and slide links as the intended user. | Live forms accept the right audience. Pending forms remain clearly labelled. Published files open and download as described. The handbook cover and View PDF open the document. Try a contents link, the last page, the return link and a download. The privacy and accessibility links work. |
| Use a narrow screen, a keyboard and print preview. For a changed interaction, also try a screen reader and reduced motion. | Labels remain readable, focus is visible, images have text equivalents where needed, and the visible link works without hover. Skip to content and the raised bottom-right Back to top link reach their targets. |

**For the AI or technical colleague.** From the repository root with Ruby, Bundler and Python 3 installed, run the following. Use the same base path for the build and checker. The example exercises the GitHub project path.

```sh
bundle install
bundle exec jekyll build --baseurl /fawfront-site
python3 _checks/check_site.py _site --baseurl /fawfront-site
bundle exec jekyll serve --baseurl /fawfront-site
```

Open the local address printed by Jekyll with `/fawfront-site/` at the end. For a domain served at its root, build and serve with `--baseurl ""` and run `python3 _checks/check_site.py _site`. The checker reads the built HTML and reports broken local destinations, assets, section links and missing core navigation. External permissions, form delivery and interactive or visual behaviour need the hands-on checks above. In the pull request, record what was tested, the outcome and anything still awaiting a real account, URL or device.

## Publishing and recovering a change

**First upload.** Upload the *contents* of the archive’s `fawfront-site/` folder to the repository root. The sibling `preview/fawfront-preview.html` is an offline snapshot for reviewers. After a GitHub edit, review a fresh build. For a fresh offline copy, build Jekyll with `--baseurl ""` and run `python3 _checks/make_preview.py _site ../fawfront-preview.html`. This optional review tool uses PyMuPDF and Pillow to generate the readable pages directly from each local PDF. The hosted site serves the original PDF in the current tab. Keep the generated HTML outside the publishing folder. Run `python3 _checks/check_preview.py _site ../fawfront-preview.html` to compare its readers and downloads with that build. When testing the snapshot, open a PDF with new tabs blocked and confirm its pages and original download both work.

**Launch and hosting.** Check the actual Pages source in **Settings → Pages**. The planned configuration is **Deploy from a branch → main → / (root)**. For the GitHub address use `url: "https://faw-research.github.io"` with `baseurl: "/fawfront-site"`. For the agreed bare IONOS domain use `url: "https://faw-research.org.uk"` with `baseurl: ""`. Keep DNS, Pages settings and any existing `CNAME` outside routine content edits. The preview banner and search-engine setting come from `preview` in `_data/research.yml`. Anyone with access to a public address can read it even in preview mode. Confirm real form access, approved privacy and accessibility wording, and the school’s launch decision before switching the flag. [GitHub Pages publishing](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

**If a change breaks the site.** Before merge, correct it on the same branch. After merge, note the affected URL, failing step and last working commit. Open the merged pull request and, when available, use **Revert** to create a reversing pull request. Review it, merge it and check the next deployment. For a single-file correction or a revert conflict, make a new branch and restore just the affected content from its last working version. Preserve later work by colleagues. A website rollback restores versioned site files. Changes in Microsoft 365, document permissions or IONOS need to be corrected in those systems. [GitHub’s revert instructions](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/reverting-a-pull-request)

**Periodic review.** Check evidence and download links, contact details, access to forms and records, and both public notices. Record the date and scope of accessibility testing. Compare governance guidance with the current school-approved versions. Update this guide whenever a route, publishing procedure or check changes.
