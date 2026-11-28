# Demo lesson · 示例课

A deliberately tiny example so you can see the whole pipeline without preparing real material.

```
demo-lesson/
├── article.md     # a short WeChat-style draft, ~220 字
└── expected.md    # what the two gates say about it
```

Run it:

```bash
python cli/beakerbeat.py lint -p wechat -f examples/demo-lesson/article.md
python cli/beakerbeat.py tone -p wechat -f examples/demo-lesson/article.md
```

Or run the built-in copy without any file at all: `python cli/beakerbeat.py demo`.

`article.md` deliberately contains a few realistic imperfections — no image slots, no empty lab-summary block, one em dash — so both gates have something to say. It is a fixture, not a template: read `skill/beakerbeat/assets/pack-template.md` for the structure you actually ship.
