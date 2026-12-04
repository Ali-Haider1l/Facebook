# Facebook TV — LG webOS

A remote-first Facebook-style experience for LG webOS TVs.

## Interface

- TV-oriented Facebook-style home screen and navigation rail
- Home, Watch, Reels, Friends, Groups, Marketplace, Notifications, Messenger and Pages shortcuts
- Facebook search shortcut
- Remote control focus, directional navigation, OK/Enter activation and Back handling
- 1080p layout with responsive fallback for smaller screens
- No Facebook password collection or local credential storage

## Important compatibility boundary

This project is an independent webOS client shell, **not Meta's official native Facebook application**. It opens the official Facebook and Messenger websites for account sign-in and live account data. It does not use private Meta APIs, scrape private account content, or bypass login, browser checks, DRM, or security controls.

Consequently, real feed content, posting, comments, messaging, Watch and Reels playback depend on Meta allowing the TV's built-in browser to use those official websites. The target device is an LG webOS 4.x TV; Meta may show an unsupported-browser message or disable features. A larger IPK cannot remove those server-side restrictions. No demo posts or fake account data are presented as real Facebook content.

## Build an IPK

A GitHub Actions workflow is included at **Actions → Build LG webOS IPK**. Run it manually or push a change to `main`. It:
1. Installs the current webOS CLI.
2. Generates the required 80×80 and 130×130 PNG icons.
3. Checks the JavaScript syntax.
4. Packages the project with `ares-package`.
5. Uploads the resulting `.ipk` as a workflow artifact.

For a local build, install Node.js 20+ and the webOS CLI, then run:

```sh
python -m pip install pillow
python - <<'PY'
from PIL import Image, ImageDraw, ImageFont
for size, name in ((80, "icon.png"), (130, "largeIcon.png")):
    image = Image.new("RGBA", (size, size), "#0866ff")
    draw = ImageDraw.Draw(image)
    font = ImageFont.truetype("DejaVuSans-Bold.ttf", int(size * 0.9))
    box = draw.textbbox((0, 0), "f", font=font)
    x = (size - (box[2] - box[0])) / 2 - box[0] - size * 0.025
    y = (size - (box[3] - box[1])) / 2 - box[1] - size * 0.12
    draw.text((x, y), "f", font=font, fill="white")
    image.save(name, "PNG")
PY
npm install -g @webos-tools/cli
ares-package .
```

## Install and test

Install the generated package on a paired TV using `ares-install --device ashikatv <package.ipk>`, then launch it with `ares-launch --device ashikatv com.ashika.facebooktv`.

The TV must be reachable over the local network and Developer Mode must be active. A failed SSH route or disabled Developer Mode prevents installation regardless of the IPK.

## Project status

The TV interface and remote-navigation shell are implemented in the repository. The IPK must still be built by the workflow and tested on the physical LG TV. Meta website compatibility cannot be confirmed without that on-device test.
