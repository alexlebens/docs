# Code Snippets & Section Indexes (`docs/Code Snippets/*.md` & `**/index.md`)

## 1. Code Snippets (`docs/Code Snippets/<topic>.md`)

Code snippet pages collect reusable CLI one-liners, PromQL queries, and SQL diagnostics.

- Use `# <Topic> Snippets` (standard H1) at the top of the page.
- Add `title="..."` attributes to fenced code blocks (` ```bash title="..." `, ` ```promql title="..." `).
- For PromQL queries, include a direct link to open the query in Prometheus below the code block.

````markdown
---
title: <Topic>
icon: <simple/<icon> or lucide/<icon>>
---

# <Topic> Snippets

Quick-reference commands and queries for <topic>.

---

## <Category>

### <Snippet Title>

<One-sentence description:>

```bash title="<Descriptive Title>"
<command>
```
````

````

---

## 2. Section Index Pages (`**/index.md`)

Index pages serve as landing pages for navigation sections (`Applications/<cluster>/index.md`, `Code Snippets/index.md`, `Hardware/index.md`, `Guides/index.md`).

- Use `<div class="grid cards" markdown>` for visual card grids linking to key pages in the section:

```markdown
---
title: <Section Name>
description: <Section summary>
icon: <simple/<icon> or material/<icon>>
---

# <Section Heading>

<Introductory paragraph.>

---

## <Subheading>

<div class="grid cards" markdown>

- :<icon-set>-<icon>:{ .lg .middle } **[<Card Title>](<target>.md)**

    ***

    <Brief description of the target page.>

    [:octicons-arrow-right-24: View <Card Title>](<target>.md)

</div>
````
