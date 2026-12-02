# Resume Parser

Parse a resume into name, title, and skills. Missing any of the three fails the parse.

People look this up as `resume parser github` when they want source code they can run, read, and change.

## Features

- Required fields are name, title, skills.
- Each field is a label and a value.
- Missing fields fail the parse.
- Blank values do not count.

## Quick start

```bash
python resume_parser.py
python test_resume_parser.py
```

## Example

```python
from resume_parser import parse
print(parse("""name: sample-name
title: sample-title
skills: sample-skills"""))
```

## How it fits together

Pass the text of the document, one labeled line at a time. parse() returns the fields.

## Limits

The labels are the words on the left of the colon. A scan still needs a text layer or OCR before this step.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
