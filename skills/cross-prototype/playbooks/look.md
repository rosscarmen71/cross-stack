# How Should It Look?

## Versions

3, or up to 5 if the user asks. Each has a different **layout**. Different colors or text are not a different version.

## Build

1. Copy `templates/switcher.html` to `<folder>/versions/index.html`. All versions are on this one page, with a button for each.
2. Follow the comment in that file. Fill in only the version blocks, and never edit the rest of the page.
3. Use the shared data it describes, so what the user adds in one version is there in the others.

**It belongs on an existing page:** show it on a copy of that page, so the user sees it in its place. Put each version's copy in `<folder>/versions/<letter>/`, in lowercase, with every file it needs, and point its block at it with `data-src`.

## Let Them Try

Open `<folder>/versions/index.html` once. The open page picks up your changes by itself, so never open it again or ask the user to reload. Tell them to flip with the buttons under the page or the arrow keys.

Ask them to do the same few things in each version: the everyday task, and the one that shows the difference best.
