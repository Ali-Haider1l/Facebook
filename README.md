# Facebook TV — LG webOS

A TV-first Facebook launcher and navigation shell designed for LG webOS TVs and remote controls.

## Current app features
- Full-screen 1080p dashboard with large, high-contrast TV controls
- Remote-friendly navigation using directional keys and OK / Enter
- Quick destinations for Home Feed, Watch, Reels, Groups, Friends, Marketplace, Notifications, and Messenger
- Search field that opens Facebook's official search page
- Direct navigation to official Facebook / Messenger destinations
- No collection or storage of Facebook passwords

## Important limitations
This is a webOS web app, not Meta's proprietary Android/iOS Facebook application. It cannot reproduce Facebook's private native features or bypass Meta's login, browser, API, DRM, or account-security restrictions. Each destination opens on the official Meta website. Whether sign-in, feed content, messaging, and video playback work depends on Facebook's current compatibility with the TV's built-in web engine and firmware.

The target TV in this project is an LG webOS 4.x device. Test on the actual television before treating any website feature as supported.

## Build and install
Use the LG webOS TV SDK / CLI to package this directory as an IPK, then install it on a paired TV with the webOS CLI. The app manifest is `appinfo.json`, entry page is `index.html`.

## Next validation steps
1. Package with the matching webOS TV SDK.
2. Install on the target LG TV.
3. Verify remote focus movement, Back behavior, and every official destination.
4. Record any Facebook browser-compatibility error shown by the TV.
