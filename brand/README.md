# The fifth design

Butter yellow `#ffeb8b`, green `#213b29`, Manrope and a three-leaf S logo, on a home page that follows Salis's shopping layout. It replaces Kambara. The name Salauz and the S logo are stand-ins until the team chooses.

| To change | Edit |
| --- | --- |
| The name | Run `python3 brand/set-brand.py --name NewName`, then update `origin` and `say` in `brand.js` |
| The logo | Run `python3 brand/set-brand.py --logo symbol.svg`, then update `symbol`, `form` and `studies` in `brand.js` |
| Headline, page text, price pins, main two colours | `brand.js` |
| Page colours, spacing, phone layout | `theme.css` |

## Adding this to the source project

This repository holds only the built site, so **publishing a new build from the source project will overwrite the links to this folder**. Copy `brand/`, `4.webp`, `street4.webp` and the four `Salauz` logo files into the source project, then make the same changes there. In the built files they are:

1. `index.html` loads `brand/theme.css` after the main stylesheet.
2. `assets/index-D7IfQUu6.js` imports `brand/brand.js` as `fifth`.
3. The fifth entries in the name list, logo list and brand story list are `fifth.name`, `fifth.logo` and `fifth.story`.
4. Links that use a name in `fifth.oldNames` open the current name.
5. The fifth home page calls `fifth.home(...)` instead of the campaign page, passing the same helpers and listings Salis uses.
6. One line on the Identity page says "leaf S" instead of "weaver".
