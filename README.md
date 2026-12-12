# Aurora Inspired for agentop

Light and dark themes adapted from the look of Aurora UI, with agentop's bundled fonts. There are two editions. Each is one JSON file.

![Aurora Inspired Effects, dark: gradient wash and violet halo around Settings](screenshots/effects-desktop-dark-settings-glow.png)

## Which file to import

| File | Theme name | Use it when | What you get |
| --- | --- | --- | --- |
| [aurora-inspired-effects.json](aurora-inspired-effects.json) | Aurora Inspired Effects (`aurora-inspired-effects`, schema 2) | Your viewer was built from agentop main at [`7004029`](https://github.com/lulurun/agentop/commit/7004029) or a descendant | Gradient tab accent, focus glow, gentle busy pulse, aurora gradient behind dialogs and drawers, strong halos |
| [aurora-inspired.json](aurora-inspired.json) | Aurora Inspired (`aurora-inspired`, schema 1) | Any viewer with theme import | Static colors, rounded shapes and soft indigo/violet shadows |

**Required viewer for the effects edition.** [agentop main](https://github.com/lulurun/agentop/tree/main) supports schema 2 starting at [`7004029`](https://github.com/lulurun/agentop/commit/7004029). The deployed viewer was verified at [`6005b19`](https://github.com/lulurun/agentop/commit/6005b19d64960c0aa92883a493981c156155120f). Use the schema-1 edition if your viewer asks for a newer agentop. If you open an older viewer at the same address while the effects edition is selected, it falls back to Default; the installed file stays available for export and can be selected again after upgrading.

The two editions have different IDs, so both can be installed side by side.

## Previews (effects edition)

| | Dark | Light |
| --- | --- | --- |
| Workspace: gradient tab, focused Select, busy halo | [desktop](screenshots/effects-desktop-dark-workspace.png), [narrow](screenshots/effects-narrow-dark-workspace.png) | [desktop](screenshots/effects-desktop-light-workspace.png), [narrow](screenshots/effects-narrow-light-workspace.png) |
| Settings: aurora backdrop and dialog halo | [desktop](screenshots/effects-desktop-dark-settings-glow.png), [narrow](screenshots/effects-narrow-dark-settings-glow.png) | [desktop](screenshots/effects-desktop-light-settings-glow.png), [narrow](screenshots/effects-narrow-light-settings-glow.png) |
| Open theme menu | [desktop](screenshots/effects-desktop-dark-theme-menu.png), [narrow](screenshots/effects-narrow-dark-theme-menu.png) | [desktop](screenshots/effects-desktop-light-theme-menu.png), [narrow](screenshots/effects-narrow-light-theme-menu.png) |
| Sidebar drawer on a narrow screen | [narrow](screenshots/effects-narrow-dark-sidebar.png) | [narrow](screenshots/effects-narrow-light-sidebar.png) |

The small effects, enlarged four times:

![Tab gradient, focused Select glow and busy halo at 4x](screenshots/effects-detail-4x.png)

The pulse is motion, which a still cannot show. [GIF](screenshots/effects-pulse.gif) / [MP4](screenshots/effects-pulse.mp4) / [five frames at 0, 1.2, 2.4, 3.6 and 4.8 s](screenshots/effects-pulse-sequence.png). The clip is one 4.8 s cycle assembled from browser captures taken every 100 ms of the animation's own timeline, enlarged; it is not a screen recording. The GIF repeats, the app plays the cycle once each time the composer starts checking or clearing.

![Busy halo pulse](screenshots/effects-pulse.gif)

The schema-1 edition's previews are the `desktop-*` and `phone-*` files in [screenshots/](screenshots/), for example [dark](screenshots/desktop-dark-workspace.png) and [light](screenshots/desktop-light-workspace.png).

## Import and reimport

1. Save the raw [effects JSON](https://raw.githubusercontent.com/lulurun/agentop-theme-aurora/main/aurora-inspired-effects.json) or [schema-1 JSON](https://raw.githubusercontent.com/lulurun/agentop-theme-aurora/main/aurora-inspired.json) to your device.
2. In the viewer, open **Settings → Import theme…**, select the file, and press **Confirm** within 15 seconds.
3. Use **Appearance** to choose Light, Dark, or Same as this device. Use **Theme** to switch between installed themes.

To update, import the newer file with the same ID, choose **Apply and review**, then **Confirm**. An identical file changes nothing.

The viewer does not fetch from this repository or from any URL, and there are no automatic updates. It reads the file you pick and stores it in that browser for that viewer address. Repeat the import for each browser and address.

## Remove or recover

In **Settings**, select **Default** in the Theme picker to keep the Aurora edition installed. To uninstall, use the theme’s **Remove** button and confirm. If you need to open the viewer with Default first, add `?theme=default` to its address (or `&theme=default` when the URL already has a query), before any `#` fragment. That visit leaves the saved theme choice in place.

## Source, attribution and license

Inspired by the [Aurora UI component catalog](https://auroraui.vercel.app/components). This is an independent interpretation, not an Aurora UI product and not affiliated with it. No Aurora UI code, fonts, artwork or URLs are included. The colors are choices informed by observing the catalog, and the effects are agentop's own bounded versions, so they do not reproduce the reference's animations (see [EFFECTS.md](EFFECTS.md)). The reference was observed once, on 2026-12-12; the site may have changed since.

The effects edition embeds one image, a gradient drawn by [tools/build_effects_theme.py](tools/build_effects_theme.py), which also rebuilds that file from the schema-1 edition. The schema-1 edition embeds no assets.

[MIT license](LICENSE) covers the authored theme data, script and documentation. Rights in Aurora UI, agentop, and their bundled assets remain with their respective holders.
