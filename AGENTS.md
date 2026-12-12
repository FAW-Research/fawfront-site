# Maintaining The FAWfront website

This is the working guide for Five Acre Wood School’s Research Unit and anyone using AI to edit its website. Keep this file beside `_config.yml` and `index.html` in the root of the GitHub repository. Staff can read it on GitHub. Codex reads repository instructions from this file. When using another AI, attach it or ask the tool to open it before editing.

[Copy the AI prompt](#a-prompt-to-give-an-ai-editor) · [Find the right file](#where-to-make-a-change) · [Settled decisions](#settled-decisions) · [Check a change](#checks-before-merging) · [Recover a version](#publishing-and-recovering-a-change)

**Status on 12 December 2026.** The site is live at https://faw-research.org.uk (GitHub Pages, HTTPS enforced) with preview mode off. All six applicant-facing Microsoft Forms links are in place. There is no external upload link yet, so external applicants email their supporting documents. The research strategy is under preparation and the optional participation guidance has no download yet. The governance groups have no members listed yet. The current handbook is version 1.2. Its PDF (restyled on 12 December 2026, same wording) is tagged, with bookmarks, British English language and alt text for Figure 1. Its editable Word source is kept outside the repository, with the Research Unit. A full screen-reader test is still to be done. Check the latest repository values and the school's approvals when picking up any of these items.

## Make one update on GitHub

1. **Start from the current files.** Open the school’s `FAW-Research/fawfront-site` repository. Use its latest publishing branch as your starting point. An older ZIP or downloaded preview can be useful for comparison, but can miss changes a colleague has made.
2. **Work on a branch.** Use the branch selector to create a short-lived branch for the update. Open the file from the table below and select the pencil to edit it, or choose **Add file → Upload files** for an image or PDF. Commit related edits to that branch. A commit saves a version you can return to.
3. **Open a pull request.** A pull request lets a colleague see exactly what would change. In **Files changed**, check the wording, URLs and list of files. GitHub’s Markdown preview shows document formatting. Use a preview built from that branch to try the actual website.
4. **Check the affected journeys.** Use the checks below. For a form or download, try it as the intended visitor. A school employee’s signed-in session can conceal an external access problem.
5. **Publish the reviewed change.** When the team is ready, merge the pull request into the publishing branch. Check the deployment in **Actions** (it takes a minute or two), open https://faw-research.org.uk and repeat the affected journey. If the page looks unstyled or old, refresh it once. Keep the pull request link as the record of the change.

## A prompt to give an AI editor

> Read the repository’s AGENTS.md and the current source. The change I want is [describe the outcome]. Use [approved text, files or links]. Work on a branch and keep the changes limited to this request. Reuse the site’s existing data, templates and artwork. Preserve the research pathways, public/private form boundaries, keyboard navigation and published links. Build the site and run the relevant checks in this guide. Show me the files changed, the preview or page to review, the checks you actually ran and anything I still need to verify. Leave the merge and publication for our review unless I explicitly request them.

If the task changes a core feature intentionally, describe the new behaviour and adjust its check alongside it. For a routine content edit, keep the existing design and dependencies. If approved wording, a live URL or a decision is missing, keep its existing status and identify the specific item for the Unit. Use fictitious project details for rehearsals.

## Where to make a change

| What needs updating | File or folder |
| --- | --- |
| Homepage wording, trees, research hub, the two illustrated guides and the four **Explore the FAWfront** cards | `index.html`. The shared header, the **Guidance and resources** menu (an icon and a one-line description per item), **Our other sites**, the back link and the footer are in `_layouts/default.html`. |
| Team, portraits, aims, placements and the **Contact us** block | `about/index.md`. See [Add a colleague profile](#common-updates). Replace `assets/thanos-vostanis.jpg` or `assets/anthony-cox.jpg` with an approved, approximately square JPG. A missing portrait falls back to initials. The single **Contact us** block is `#contact` on this page. The footer and other pages link to it. |
| Research governance | `research-governance/index.md` holds the overview and two illustrated tiles. Each group has its own page: `research-governance/ethics-committee/index.md` and `research-governance/advisory-group/index.md`. Their remit wording comes from the handbook. Members come from `_data/governance.yml`. |
| Our other sites | The `other_sites` list in `_data/research.yml` supplies the header menu item and the tiles on `our-other-sites/index.md`. Each entry has `name`, `url`, `icon`, `tagline` and `summary`. The icons are symbols in `_includes/woodland-symbols.html`. |
| Page not found | `404.html`. GitHub Pages shows it for any address that does not exist. |
| Who should apply and guidance for pupils and families | `choose-a-route/index.md` and `pupils-and-families/index.md`. Keep the audience headings and their links. |
| Application guidance | `external-researchers/index.md` and `staff/index.md` contain their own Steps 1 and 2. The ribbon is in `_includes/pathway-nav.html`. Both routes share `_includes/project-decision.html` and `_includes/project-follow-up.html`. |
| Online forms, downloads and contact details | `_data/research.yml`. This supplies the shared mailbox, form links, document paths, handbook version, other sites and preview setting. Show the email address with `{% include email-address.html %}`, which prints the address as text with a **Copy address** button. |
| Research Culture Charter | `charter/index.md` holds the introduction and motto. Edit approved branch wording once in `_includes/charter/engage.md`, `conduct.md` or `reflect.md` in that folder. Each branch page and the print version use the same text. |
| Handbook, strategy and evidence directory | `guidance/index.md` displays the school documents. `_data/evidence.yml` supplies resource entries, countries and branch labels. The interactive map and lists use `_includes/evidence-tree.html` and `_includes/evidence-category.html`. |
| News, projects, posters, papers and slides | Create one Markdown file per item in `_work/`. GitHub lets you type the folder name as part of the filename when adding its first entry. `_data/work_sections.yml` defines the sections and their order. Each section lists its published entries newest first. |
| Public notices | `privacy/index.md` and `accessibility/index.md`. Update them when actual data handling, accessibility findings or contact arrangements change. |
| Shared layout and interactions | `_layouts/content.html`, `assets/site.css` and `assets/site.js`. The homepage artwork and its clickable outlines are paired with `_includes/grove-shapes.html`. Shared icons are symbols in `_includes/woodland-symbols.html`. Changes here can affect several pages. The layout adds `?v=` and the build time to the CSS and JavaScript links, so visitors get the new styles after each publish. Keep that pattern if you add another stylesheet or script. |

Page files start with settings between two lines of `---`. Preserve those lines and the existing `layout`, `section` and pathway settings. The useful settings are `title`, `description` (the coloured introduction), `motto`, `page_icon` (a symbol name from `_includes/woodland-symbols.html`), `back_label` (how other pages name this one in their back link) and, for a page that sits under another, `parent_url` and `parent_label`. In YAML data files, match the surrounding indentation using spaces. Use the existing Liquid `relative_url` pattern for internal page and asset links so they also work at GitHub’s project address.

## Common updates

**Activate or change a form.** In `_data/research.yml`, use the applicant-facing **Collect responses** link supplied by the Unit. All six form fields were filled on 12 December 2026. Form links open in a new tab. An empty form field displays the site’s pending message. Form editor, collaboration, response-workbook and results links belong in the school’s systems.

| Field | Where it is used |
| --- | --- |
| `external_part_1` | External applicants’ Step 1 application. |
| `external_upload_url` | Separate upload for Step 1 documents. When blank, Step 1 gives instructions for the shared research mailbox. |
| `staff_part_1`, `staff_part_2` | The two forms completed by Five Acre Wood Staff Members. |
| `amendment_form`, `incident_form`, `closure_form` | Shared actions on both pathways during a project and at closure. |

Rehearse an external change using an outside university or work account and a sample document. Match the response and document by project title, lead applicant name and FAW ID if one has been issued. Confirm the applicant cannot browse other submissions. Check response workbooks, uploads and the shared mailbox in Microsoft 365. Within school, access to application and governance records is for Research Unit members and Senior Leadership Team members who need it for their role. Keep applications, identifiable pupil information, internal reviews, credentials and private links out of the public repository and AI prompts.

**Add a colleague profile.** In `about/index.md`, copy one `{% include team-member.html ... %}` line and change `initials`, `name`, `role` and `bio`. For a photo, upload an approved, roughly square JPG to `assets/` (for example `assets/firstname-lastname.jpg`) and set `portrait` to its path. Leave `portrait` out to show the initials instead. Get the colleague's agreement to their wording and photo first.

**Add members to a governance group.** In `_data/governance.yml`, replace `[]` after `ethics_committee` or `advisory_group` with entries in the format shown in that file's comments (`name`, `initials`, `role`, optional `portrait` and `bio`). While a list is empty, its page says the members will be added in due course. The school decided on 12 December 2026 not to name members on the site for now, so wait for the Unit's go-ahead.

**Add another of the school's sites.** Copy an entry in `other_sites` in `_data/research.yml`. Describe the site neutrally, using what it says about itself. Reuse an existing `os-` icon or add a new symbol to `_includes/woodland-symbols.html`.

**Add a page.** Copy a similar page folder, such as `research-governance/advisory-group/`, and edit its settings and text. Use `layout: content`. Give it a `back_label`, and `parent_url` and `parent_label` if it sits under another page. To list it in the **Guidance and resources** menu, copy a menu item in `_layouts/default.html` with its icon and one-line description. Add the new address to the page lists in your checks.

**Replace a handbook or publish guidance.** Replace the approved PDF at `assets/research-handbook.pdf` to preserve existing links. Update `handbook_version` and the handbook entry on the accessibility page. For the approved strategy, set `research_strategy` to its PDF path or public URL. While blank, it reads **Under preparation**. When the study moves to a new stage, update the wording in `about/index.md` and the strategy card in `guidance/index.md` together. The optional participation guidance uses `consent_guidance`. For documents on another host, the corresponding `*_download` field can supply a separate download link. Open the viewer and download the actual file to check its edition and access. **View PDF** links open in a new tab and say so to screen readers. The site checker fails if one does not.

**Edit the handbook in Word.** Edit the styled Word source (`Research Handbook V1.2 - styled.docx`, kept by the Research Unit), not the PDF. Keep the approved wording, including the named contact in section 5.1. The beige page colour is a Word page colour. Word leaves it out of a print or PDF unless **Print background colors and images** is ticked (on Windows: **File → Options → Display → Printing options**; on a Mac: **Word → Preferences → Print**). Each part divider starts a new page with the paragraph setting **Page break before**. Use that rather than a manual page break, which can leave a blank page. To export, choose **File → Save As → PDF**, then in **Options** tick **Document structure tags for accessibility** and **Create bookmarks using Headings**. Check the PDF's page count, page colour, bookmarks and Figure 1 before replacing `assets/research-handbook.pdf`.

**Add a directory resource.** In `_data/evidence.yml`, copy an entry under its category and edit `title`, `url`, `description` and `place`. The three organisation collections feature government agencies, university research groups, scholarly societies and verified nonprofits. Check who publishes the specific resource, what evidence supports it and who it is for. Record an official or registry link in `publisher_source`. Leave commercial providers and unverified recommendations out of these organisation collections. Free material or a .org address alone does not establish the operator’s status. Use `uk` for UK resources, including England, `us` for a US resource and `international` for a global resource. Mention a narrower area in the description when it matters. Keep category IDs stable for bookmarks. Each category's `lead` is the short introduction shown above its list.

**Add a journal.** Copy a journal in the `research-journals` category. Use its official title, a short description, the individual journal homepage in `url` and the publisher or scholarly society in `source`. Open the link and check the journal title and latest articles. Some full texts require library access. The notebook at the roots opens this list. The three coloured branches and the notebook use the shapes in `_includes/evidence-tree-art.svg` for both the drawing and the clickable areas. Keep the `branch` keys in the directory data aligned with those shapes and their label colours in `assets/site.css`.

**Add a publication or update.** Create a file such as `_work/project-update.md`. Copy the full example in `README.md`. Set its `title`, `date`, `kind` and `summary`, then write the public text below the settings. Use `impact` for an observed change you can substantiate. For a poster or paper, `pdf` supplies both reading and downloading. For slides, supply a readable PDF or public `view_url` alongside the original `slides` download. A publisher page can use `view_url` alone when public redistribution is unavailable. Check permission to share each file. **Our work and impact** is always in the header. Until the first entry is published, the page says the work is coming soon and lists the sections to come.

**Where work appears.** Use one source entry and one copy of each file. Set `kind` to `Project update`, `Poster`, `Paper` or `Presentation` for a single category. An entry without a recognised kind appears under **News and project updates**. If a project has several outputs, add an explicit list such as `sections: [news, posters, presentations]`. The other available format key is `papers`. Each listed section then links to the same entry. **Impact in school** appears automatically when an entry has a substantive `impact` statement explaining the observed change and its evidence. Empty sections stay hidden. To introduce a new format, add its stable ID, public title, kind and existing illustration name to `_data/work_sections.yml` and use that ID in the entry. After adding content, check the relevant headings, item links, document views and downloads.

**Keep uploads small.** Optimise images and store each public file once. Use a school-approved public host for large or frequently revised decks and check its links signed out. GitHub’s browser uploader accepts up to 25 MiB per file. The published Pages site has a 1 GB limit, and previous versions of large assets remain in Git history. [GitHub file limits](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github) · [Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)

## Research decisions the website must communicate accurately

- **External projects.** External ethics approval comes first. The Unit reviews Part 1 **and its supporting documents**. Only an in-principle decision triggers the privately issued Part 2 link. Part 3 covers acceptance and the authorised FAW decision. Keep external Part 2 and private Part 3 links out of public navigation and source.
- **Internal projects.** Staff discuss resources with their line manager, then complete Parts 1 and 2. The Unit reviews them together. Route staff dissertations by who leads the project. Direct shared or uncertain leadership to the Unit.
- **Acceptance and starting.** The applicant types their name and date and confirms from their own university, school or work account. Any required supervisor confirms separately. For a form open to anyone, follow the Unit’s agreed account-confirmation route. The applicant’s acceptance and FAW’s signed approval are separate events. Activity starts only after initial or revised approval and once its recorded start date is reached.
- **During and after.** Preserve the distinction between a planned amendment and reporting an incident or deviation. Closure applies when school involvement ends, including projects completed, continuing elsewhere, ended early or registered but never started. Keep findings and accessible participant feedback in the closure guidance.
- **Pupils and families.** Address pupils directly in their own section. Parents and carers can decline without pressure, get accessible information in advance and ask questions before deciding. Explain ongoing assent, respect for dissent and continued teaching and support. The school’s current approved governance documents govern any policy change.

## Settled decisions

The Unit made these decisions on 12 December 2026. Keep them unless the Unit changes them.

- **Publishing.** Publish now and finalise as we go. Preview mode stays off.
- **Contact.** The only email address on the site is the shared research mailbox. It is shown as text with a **Copy address** button. There are no email (`mailto:`) links. One **Contact us** block on The FAWfront page (`/about/#contact`) serves everyone. Other pages point to it in one line.
- **Governance groups.** Each group has its own page under **Research governance**. Do not name members on the site for now. The handbook keeps its named contact.
- **Pupils, families and carers.** Keep it as one page with its **Who is this for?** chooser. Consent is the formal permission. Parents and carers can decline for themselves and their child with no effect on the child's education or support.
- **Navigation.** **Guidance and resources** is a menu with an icon and a one-line description per item. **Our other sites** is one header item that opens a page of tiles. **Our work and impact** is always shown.
- **Links.** Form links, **View PDF** and links to other websites open in a new tab and say so.
- **Research tree.** List only resources run by public bodies, universities, scholarly societies or verified nonprofits, with the evidence in `publisher_source`.
- **Wording.** The header reads "The FAWfront: Research, Innovation & Evidence into Practice". The homepage heading is "Where ideas grow into better practice". The motto is "Rooted in Five Acre Wood. At the forefront of practice."

## Checks before merging

For a small edit, run the build and check the affected row below. For changes to navigation, layouts, illustrations, forms or shared code, walk through all relevant rows.

| Try this in the built preview | What should happen |
| --- | --- |
| Hover over a homepage tree or its label, then use Tab and Enter. Repeat on a phone. | External researchers, The FAWfront and Internal research open the matching route in the same order as the header. The hub opens About. The route chooser and family guide each have a separate illustration and destination. |
| Open both application routes and choose each stage. Open a saved stage link and use browser Back. | The correct panel opens for `#part-1`, `#part-2`, `#part-3`, `#during-project` and `#project-closure`. The email checklist link reaches `#project-email` on wide and narrow screens. Printing includes all stages. |
| Select the charter branches, resource branches and journal notebook by picture and label. | Charter branches open their reading pages and return to the tree. Charter print includes all approved sections. Each research tree branch opens its matching collection. Resource entries show their country or International label. Each journal title in the notebook opens its official homepage. |
| Open the family guide and try its two audience links. | Each jumps to the named section, and its return link goes back to **Who is this for?**. The parent’s right to decline and ask questions is visible before the terms consent, assent and dissent. The suggest-a-question line reaches **Contact us**. |
| Open **Guidance and resources** in the header, then each item. Open **Research governance** and both tiles. Follow a link between pages and use the back link. | The menu stays inside the window at every width and closes with Escape. Each tile opens its own page. The back link names the page you came from, or the parent page when you arrived directly. |
| Open form, PDF and slide links as the intended user. | Live forms accept the right audience. Pending forms remain clearly labelled. Published files open and download as described. The handbook cover and View PDF open the document in a new tab. Try a contents link, the last page, the return link and a download. The privacy and accessibility links work. |
| Use a phone (about 375 px wide), a tablet (768 and 1024 px, upright and on its side), a keyboard and print preview. For a changed interaction, also try a screen reader and reduced motion. | Nothing runs off the side of the screen, labels remain readable, focus is visible, images have text equivalents where needed, and the visible link works without hover. Skip to content works. The bottom-right Back to top link appears only after you scroll down, and returns to the top. A made-up address shows the **Page not found** page. |

**For the AI or technical colleague.** From the repository root with Ruby, Bundler and Python 3 installed, run the following. The live site is served at the domain root, so the base path is empty. If the build stops on a character error, set `LANG=C.UTF-8` first.

```sh
bundle install
bundle exec jekyll build
python3 _checks/check_site.py _site
bundle exec jekyll serve
```

Open the local address printed by Jekyll. The checker reads the built HTML and reports broken local destinations, assets, section links, missing core navigation, and View PDF links that do not open in a new tab. External links, permissions, form delivery and interactive or visual behaviour need the hands-on checks above. An automated accessibility check (such as axe, for WCAG 2.2 AA) and a run at phone, tablet and desktop widths are worth doing after a change to shared layout or styles. In the pull request, record what was tested, the outcome and anything still awaiting a real account, URL or device.

## Publishing and recovering a change

**Offline review copy.** For a single HTML file that reviewers can open without the website, build with `bundle exec jekyll build` and run `python3 _checks/make_preview.py _site ../fawfront-preview.html`. This optional tool uses PyMuPDF and Pillow to generate readable pages from each local PDF. Keep the generated HTML outside the repository. Run `python3 _checks/check_preview.py _site ../fawfront-preview.html` to compare its readers and downloads with that build.

**Hosting.** **Settings → Pages** publishes **Deploy from a branch → main → / (root)** at the custom domain `faw-research.org.uk`, with **Enforce HTTPS** on. `_config.yml` has `url: "https://faw-research.org.uk"` and `baseurl: ""`, and the `CNAME` file holds the domain. The domain and its DNS are at IONOS. Email is switched off for the domain, so nobody can send email from it. Keep DNS, Pages settings and the `CNAME` file outside routine content edits, and agree any change with the Unit first. The preview banner and search-engine setting come from `preview` in `_data/research.yml`, which is `false` on the live site. [GitHub Pages publishing](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

**If a change breaks the site.** Before merge, correct it on the same branch. After merge, note the affected URL, failing step and last working commit. Open the merged pull request and, when available, use **Revert** to create a reversing pull request. Review it, merge it and check the next deployment. For a single-file correction or a revert conflict, make a new branch and restore just the affected content from its last working version. Preserve later work by colleagues. A website rollback restores versioned site files. Changes in Microsoft 365, document permissions or IONOS need to be corrected in those systems. [GitHub’s revert instructions](https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/reverting-a-pull-request)

**Periodic review.** Check evidence and download links, contact details, access to forms and records, and both public notices. Record the date and scope of accessibility testing. Compare governance guidance with the current school-approved versions. Update this guide whenever a route, publishing procedure or check changes.
