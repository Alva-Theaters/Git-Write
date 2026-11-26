"""fountainless: write screenplays as Python, export Final Draft .fdx (git-friendly)."""
from xml.sax.saxutils import escape

_EXT = {None: "", "VO": "V.O.", "OS": "O.S.", "OC": "O.C.", "CONT": "CONT'D"}


class Screenplay:
    def __init__(self, title="Untitled"):
        self.title = title
        self.items = []  # (paragraph_type, text)

    def scene(self, heading):
        self.items.append(("Scene Heading", heading.upper()))

    def action(self, text):
        self.items.append(("Action", text))

    def transition(self, text="CUT TO:"):
        self.items.append(("Transition", text.upper()))

    def character(self, name):
        return Character(name, self)

    def _say(self, name, line, paren=None, type=None):
        ext = _EXT.get(type.upper() if type else None, type)
        cue = name.upper() + (f" ({ext})" if ext else "")
        self.items.append(("Character", cue))
        if paren:
            self.items.append(("Parenthetical", f"({paren.strip('() ').lower()})"))
        self.items.append(("Dialogue", line))

    def to_fdx(self):
        out = ['<?xml version="1.0" encoding="UTF-8" standalone="no" ?>',
               '<FinalDraft DocumentType="Script" Template="No" Version="5">',
               "  <Content>"]
        for ptype, text in self.items:  # one paragraph per line => clean git diffs
            out.append(f'    <Paragraph Type="{ptype}"><Text>{escape(text)}</Text></Paragraph>')
        out += ["  </Content>", "</FinalDraft>", ""]
        return "\n".join(out)

    def save(self, path=None):
        path = path or self.title.replace(" ", "_") + ".fdx"
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(self.to_fdx())
        return path


class Character:
    def __init__(self, name, script):
        self.name, self.script = name, script

    def __call__(self, line, paren=None, type=None):
        self.script._say(self.name, line, paren, type)
