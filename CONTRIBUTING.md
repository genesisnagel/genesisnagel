# Contributing to the portfolio

## Suggest a project

[Open the project form](https://github.com/genesisnagel/genesisnagel/issues/new?template=project.yml) and link to the original public source. You can nominate someone else’s work. Say how you know the project and use the creator’s public credit.

Issues and pull requests are public. Keep credentials, private files, personal contact details and confidential reports out of them. Share only material you have permission to publish.

## Propose a change

Fork this repository, create a branch and open a pull request against `main`. For a listing, add a short entry under **Community projects** in README.md. Include the title, source link, creator, purpose and one result a reader can check. Link any related issue. Keep source code in the original project.

## How review works

Nova Nagel or a designated reviewer checks the source, attribution, reuse terms and example. A reviewer may request a correction or decline a listing. Keep third-party work credited to its original author. If you want a listing corrected or removed, open an issue with its link and the requested change.

## Publish a portfolio project on GitHub Pages

Once a project is reviewed and added to `main`, the [live directory](https://genesisnagel.github.io/genesisnagel/) discovers it automatically. Issues, open pull requests and unreviewed third-party code stay off the site. For community listings, keep the original creator’s credit and source link in the project guide. Only include material approved for publication.

1. Create a folder such as `projects/paper-tower/`. Use lowercase letters, numbers and single hyphens.
2. Start its `README.md` with a title and one short paragraph in plain text. What can someone change? What should they notice? Why does it matter? This text appears on the homepage. Put links, badges, technical notes and credits below it.
3. Add a tested `index.html` whenever practical. Start with a working example and let readers change an input, make a choice or compare outcomes. Use a self-contained page or reference sibling JavaScript and CSS files directly. The builder copies only those scripts and styles. Inline other assets or extend and test the builder before relying on them.
4. Link the live project beside its explanation in the portfolio README. For the example folder the URL ends in `/genesisnagel/projects/paper-tower/`. Keep the project guide accessible. No manual homepage card is needed. After publication, use GitHub’s repository activity to add the date and time of the first push containing the project on `main` immediately after its title link in the **Plain-language guide** column. Use New York time with EST or EDT and keep the original timestamp through later edits.

For a question that works with a simple prediction, the builder can create the interaction from the README alone. Without an HTML file, use this format.

```markdown
# How many squares?

Count the squares in a two-by-two grid. Try counting again after changing the size of the square you look for.

## Try it

A grid contains four small squares. How many squares can you find in total?

## Answer

Five. The four small squares form one large square too.
```

The reader can reveal the answer with a click. For an example that cannot be interactive, use a `## Worked example` paragraph and explain the limitation in the guide. A plain overview remains available if neither format fits. The site uses the first paragraph of each section as plain text.

From the repository root, run `python3 -I .github/test_pages.py` and `python3 -I .github/build_pages.py` with a fresh output directory. Open `_site/index.html`, try the example and check the result. After publication, check the Pages workflow and the live project link. Existing custom cards in `start.html` are preserved. For the offline ZIP, open each new project’s own HTML file directly.

## About these projects

The research and writing in the eight philosophical papers on Kabbalah, safe dissent, permanent alignment, the Tanya, promising and identity were produced substantially by generative AI systems. So were the research and writing in Two Claims and The Last Word, historical papers on Nazi antisemitism. Each paper identifies its sources and contributors.
