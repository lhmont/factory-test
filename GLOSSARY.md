# factory-test

Small text helpers that turn human-readable text into URL-friendly forms and back.

## Language

**Title**:
Human-readable text, such as a page or post heading, that a **Slug** is made from.
_Avoid_: Heading, name, label

**Slug**:
A URL-friendly form of a **Title**: lowercase ASCII letters and digits grouped into words joined by single dashes, like `hello-world`.
_Avoid_: Permalink, handle, URL key

**Slugify**:
Turning a **Title** into a **Slug**. This loses accents, punctuation and capitals.
_Avoid_: Sanitize, urlize

**Unslugify**:
Turning a **Slug** back into a **Title** with each word capitalised. Whatever **Slugify** lost stays lost, so the result can differ from the original **Title**.
_Avoid_: Deslugify, titleize, humanize
