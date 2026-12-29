# Profile artwork

These scripts draw every image in `profile/img`. The output is plain SVG with CSS animations.

```sh
pip install pillow fonttools brotli
python art/build.py
```

| To change | Edit |
| --- | --- |
| App cards and buttons | `cards.py` |
| Header with the crown | `banner.py` |
| Closing scene with Sharkle | `sea.py` |
| A screenshot | replace the PNG or JPG in `src`, same size |

Fonts: Anybody and DM Sans, SIL Open Font License. Chess pieces: cburnett set by Colin M.L. Burnett, GPL-2.0-or-later.
