# Aurora Inspired for agentop

A standalone schema-1 theme with light and dark appearances. It adapts Aurora UI’s indigo selections, rounded controls, and layered surfaces to the agentop workspace. Indigo halos pick out menus and violet halos lift dialogs. The package uses agentop’s bundled fonts.

| Dark workspace | Light workspace |
| --- | --- |
| ![Dark workspace with sidebar, session tabs and terminal](screenshots/desktop-dark-workspace.png) | ![Light workspace with sidebar, session tabs and terminal](screenshots/desktop-light-workspace.png) |

[Dark Settings and theme menu](screenshots/desktop-dark-theme-selector.png) · [Light Settings and theme menu](screenshots/desktop-light-theme-selector.png) · [Dark phone preview](screenshots/phone-dark-workspace.png) · [Light phone preview](screenshots/phone-light-workspace.png)

## Install and update

1. Save [aurora-inspired.json](aurora-inspired.json) as a local file. If viewing the repository through a Git host, download the raw JSON.
2. In the agentop viewer, open **Settings → Import theme…**, select the file, and press **Confirm** within 15 seconds to keep the preview.
3. Use **Appearance** to choose Light, Dark, or Same as this device. Use **Theme** to return to an already installed theme.

A separate repository can hold and version the file. The viewer imports it from disk and stores it in the current browser origin. It has no Git or URL loader, registry, or automatic updates.

For a new revision, save the updated file and import it again. Keep the ID `aurora-inspired`. If the bytes changed, select **Apply and review**, then **Confirm**. An identical file leaves the installed copy in place. Repeat the import for each browser and viewer origin that should use the theme.

## Remove or recover

In **Settings**, select **Default** in the Theme picker to keep Aurora Inspired installed. To uninstall, use the theme’s **Remove** button and confirm. If you need to open the viewer with Default first, add `?theme=default` to its address (or `&theme=default` when the URL already has a query), before any `#` fragment. That visit leaves the saved theme choice in place.

## Source and license

Inspired by the [Aurora UI component catalog](https://auroraui.vercel.app/components), particularly its sidebar, Preview/Code switch, inputs, dropdowns, dialogs, and animated button examples. This is an independent interpretation. The import file contains original token choices and uses zero embedded assets. The preview images show agentop running with sample sessions.

Schema 1 supports static colored shadows and built-in motion presets. Here, the lively preset changes existing transition timing and respects reduced motion. The Aurora UI examples also use animated glows, active-state pulse, and gradients. Those effects need renderer support for the relevant states and surfaces. See [effect notes](EFFECTS.md) for the intended follow-up.

[MIT license](LICENSE) covers the authored theme data and documentation. Rights in Aurora UI, agentop, and their bundled assets remain with their respective holders.
