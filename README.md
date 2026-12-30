# Data Science & Analytics | Sanjay Kumar Tummala

[Portfolio](https://sanjaykumar2607.github.io/DataScience/) · [CityPulse](https://sanjaykumar2607.github.io/DataScience/CityPulse/dashboard/) · [RetailLens](https://sanjaykumar2607.github.io/DataScience/RetailLens/)

## Add a new project

1. Publish the project at its own URL. It can live in a separate repository or on another host.
2. [Edit projects.json](https://github.com/sanjaykumar2607/DataScience/edit/main/projects.json). Add a new object inside the array, with a comma between projects. Put featured work first.
3. Replace the example text and links below with your own. Commit to main, check [deployment status](https://github.com/sanjaykumar2607/DataScience/actions/workflows/pages.yml), then open the live project from the portfolio.

```json
{
  "title": "Project name",
  "category": "Business domain",
  "summary": "What question did you investigate?",
  "finding": "Describe your method, a measured result and its limitation.",
  "tools": ["Python", "SQL"],
  "live": "https://example.com/project/",
  "label": "Open project",
  "source": "https://github.com/OWNER/REPOSITORY",
  "image": "./assets/preview.webp"
}
```

Only title, category, summary, finding and live are required. Omit source for private projects. For a preview, add a public screenshot to assets and set image to its relative path. Omit image to use a text card. The button defaults to “Open dashboard”. Use HTTPS for external links. Card order follows the file.

## Analysis and publishing

- [CityPulse](CityPulse/) analyzes 17,436 transportation requests and separates data quality issues from closure performance.
- [RetailLens](RetailLens/) analyzes e-commerce sales and groups 4,338 identified customers by recency, frequency and spend.

The landing page reads aggregate RetailLens data at build time. It compares December 2010 through November 2011. December 2011 is excluded because coverage ends on the ninth.

Run `node build.mjs` with Node 22 or later and open `_site/index.html`. This generates static project cards, validates local links and copies the two existing dashboards from their docs directories without changing them. External projects only need a link. Edit the introduction, research and contact information in `index.html`, styles in `portfolio.css` and chart interactions in `chart.js`. The Pages workflow publishes the assembled site. Each analysis has its own verification workflow.
