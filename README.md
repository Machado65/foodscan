# FoodScan launcher

Launcher page for FoodScan, my meal diary that runs inside Claude. Installed from Chrome on Android, it puts its own icon on the home screen (a loaded barbell) and opens FoodScan in one tap. The icon of a page added straight from claude.ai is always Claude's, because Android takes it from the claude.ai page around the app.

- `index.html`: opened from the icon (`?app=1`), it goes straight to FoodScan; opened by hand, it shows the button and how to install it. Its text follows the phone's language (English or Portuguese).
- `manifest.webmanifest` and `sw.js`: make the page installable as an app.
- `icons.py`: draws the PNG icons (`python3 icons.py`, needs Pillow).

Page: https://machado65.github.io/foodscan/
