# Icon sources

| Source | Repository | Files |
| --- | --- | --- |
| lucide | `lucide-icons/lucide` | `icons/<kebab-name>.svg`; UI glyphs only, because lucide-react 1.0 removed all brand icons |
| lobe-icons | `lobehub/lobe-icons` | `packages/static-svg/icons/<name>.svg`, plus `<name>-color.svg` for a brand with a color variant |
| svgl | `pheralb/svgl` | `static/library/<name>.svg` |
| simple-icons | `simple-icons/simple-icons` | `icons/<slug>.svg`; the slug is the brand name lowercased with punctuation stripped |
| The vendor | its own, such as `zed-industries/zed` | an app's assets (`assets/icons/ai_zed.svg`) or its docs site (`docs/public/branding/svg/` in `better-auth/better-auth`), then the press or brand page of its site |

## Search

Search the recursive tree, because a directory listing through the contents API stops at 1000 files without saying so, and lobe-icons and svgl both have more:
```
gh api "repos/<owner>/<repo>/git/trees/HEAD?recursive=1" --jq '.tree[].path' | grep -i <name>
```
For a vendor repository, filter with `grep -iE 'logo|icon|brand|mark'`.

## Confirm a lucide export

Kebab-case file names map to PascalCase lucide-react exports (`arrow-up.svg` becomes `ArrowUp`):
```
node -e "process.exit(Object.hasOwn(require('lucide-react'),'ArrowUp')?0:1)"
```

## Fetch and extract

Fetch the SVG to a file, pull the path data out with a script, and write that output into the component by script too. Vendor the SVG rather than adding an icon package as a dependency.
```
gh api repos/<owner>/<repo>/contents/<path/to/icon.svg> -H "Accept: application/vnd.github.raw" > /tmp/icon.svg
node -e "console.log((require('fs').readFileSync('/tmp/icon.svg','utf8').match(/ d=\"[^\"]+\"/g) || []).join('\n'))"
```

## Platform notes

- WeChat WXSS strips `mask` and `-webkit-mask`, so a themed icon there needs a per-theme base64 data URI `background-image`.
- ImageMagick's MSVG renderer drops stroked paths, so rasterize an SVG through a real browser engine.
