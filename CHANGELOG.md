# Changelog

## 2026.12.23-33 (v0.2.0-beta.8 — desktop installers and Firefox fixes)

- Add a Linux and macOS installer for Full and Lite alongside the Windows installers.
- Keep Lite search-engine choices clickable and keep playing tabs' favicon and audio button separate.
- Restore the screenshot chooser icon and native Download button styling in both editions.
- Keep Full's address editor focused when Firefox would automatically open Downloads.

## 2026.11.18-32 (v0.2.0-beta.7 — Lite tab closing motion)

- Center Lite's remaining tab as the closing tab shrinks, keeping both
  transitions synchronized instead of moving left before recentering.
- Keep the expanded single tab inside Firefox's tab strip controls near the
  narrow-layout cutoff.
- Add real Firefox checks for closing either tab at narrow, medium and wide
  window sizes.

## 2026.11.16-31 (local — Lite click editing)

- Enable left-click editing in Lite's inline horizontal layout through the native
  address input, without AutoConfig or privileged JavaScript. Selecting a background
  page still only selects it; the next click on its title edits. Hover stays inert.
- The inline title centre uses native input middle-click behavior and keeps the
  tab open. Native closing remains available on the exposed tab edge and close button.

## 2026.11.16-30 (v0.2.0-beta.6 — native editor middle-click)

- Keep left-click editing/search in Full and restore native middle-click behavior
  in its address field. Middle-clicking the editor no longer closes the tab.
- Native middle-click closing on browsing tabs remains available.

## 2026.11.10-28 (v0.2.0-beta.5 — Full / Lite editions)

- Restore Full as the guarded AutoConfig edition: selected-tab left click edits,
  middle click inside the editor closes, and hovering only highlights.
- Make Lite the profile-only CSS edition, including anchor editing, reduced-motion
  aware animations and no loader/privileged runtime. Remove hover-to-edit.
- Keep smaller multi-tab capsules (Full up to 160px, Lite fixed 240px), preserving
  the wide single-tab appearance and Full’s expanded editor.
- Add Full’s GitHub release updater: verified staging, normal-shutdown application
  for next startup, custom CSS preservation, rollback and Tools-menu controls.
  Never update existing AutoConfig, policies or browser installation files.
- Add edition manifests, explicit Full/Lite ZIP names, updater migration/recovery,
  read-only loader reuse and real Firefox restart/security regression coverage.

Earlier local beta.5 drafts below used the name “Compatible Full”; this edition
is now Lite. Those drafts were not published.

## Local changes — smaller multi-tab capsules

- Reduce ordinary multi-tab capsules from 280px to 240px in Compatible mode, keeping fixed widths across selection and focus. Adjust editor padding to retain usable text space and the native right-edge close target.
- Reduce normal multi-tab capsules from at most 180px to 160px in the optional JavaScript mode. Keep single-tab capsules and expanded editing space unchanged.
- Reuse a completed, matching WhiteSur loader read-only when the optional JavaScript method is explicitly selected. Do not rewrite its installation metadata or request elevation just to reuse it.
- The JavaScript method retains left-click editing and middle-click closing inside the selected tab's editor. Compatible mode retains native mouse handling; CSS cannot route those buttons differently over the native input.

## 2026.11.10-26 (Compatible CSS motion)

- Add a 140ms title/editor crossfade and hover colour/shadow transitions without changing tab or editor widths.
- Add subtle 160ms capsule fade/slide/scale effects during native tab opening and closing. Keep native tab removal and width-transition completion intact; do not retain detached snapshots.
- Respect reduced motion for every new effect. Add 14 native frame-sampling checks, bringing Compatible coverage to 64 checks with existing AutoConfig and policy still active.

## 2026.11.10-25 (v0.2.0-beta.5 — Full without AutoConfig)

- Default Full to Compatible profile CSS, preserving existing AutoConfig and enterprise/security configuration. Keep legacy AutoConfig as explicit opt-in and Lite as Classic.
- Anchor the real native address field to the selected tab where supported; retain the centred single capsule, native suggestions, controls, titles/favicons and adaptive theme colours.
- Keep a usable separate address/tab layout at narrow widths, without anchors and for pinned selections. Preserve vertical tabs. Keep toolbar controls above the editor during native smooth scrolling.
- Detect conservative AutoConfig conflicts and refuse rewriting even owned cfg/pref-loader files. Do not copy policy-managed installations into new runtimes. Extend read-only diagnostics.
- Test real Firefox with active synthetic AutoConfig and enterprise policy, keyboard/mouse entry, crowded tabs, native window dragging, themes, fullscreen, private windows, customization and locked stylesheet behavior.
- Document feature differences, unsupported privileged behaviors, and the evaluated extension/policy alternatives. Include upstream license notices in both release archives.

## 2026.11.02-24 (v0.2.0-beta.4 — Centred Tabs and Favicons)

- Centred tab titles and native address/search text, placing the favicon directly beside the text. Preserved native editing, autocomplete, selection, engine/security controls, and long-address scrolling.
- Made a single ordinary tab a smaller centred capsule, capped at 580 px and responsive to the available toolbar space. Adding a second tab animates it into the compact layout; closing back to one animates it into the centre. Pinned tabs keep their icon size, and reduced-motion settings still apply.

## 2026.10.26-23 (v0.2.0-beta.3 — Compact Tabs and Lite)

- Added a Lite ZIP containing only the classic userChrome theme and a CSS-only installer, plus `Install-Lite.cmd` in the Full archive and source checkout.
- Added automated Full/Lite packaging, checksums, ZIP installation tests, and a version-tag release workflow that publishes both editions after validation.
- Restored native window dragging and double-click maximize/restore on empty editable-tab toolbar space in narrow windows. Kept actual controls clickable and disabled caption dragging during tab reordering.
- Fixed + clicks while editing: keep the original tab expanded through mouseup so the new-tab button cannot move out from under the pointer. New tabs fade and slide into place using the same timing as the editor.
- Added short expansion/collapse and fade animations for the native editor, plus a fading tab-close snapshot and smooth movement of surviving tabs. Firefox still completes native tab removal immediately to prevent invisible gaps.
- Enabled middle-clicking the search field to close its selected tab; releasing outside the field cancels the close gesture.
- Respected reduced-motion settings and cleaned up interrupted animations during switching, dragging, customization, or disabling.
- Made the first click on a background tab select it normally; clicking the selected tab opens editing. New tabs and keyboard address shortcuts remain ready to type.
- Separated the selected-tab state from editing: website tabs show normal titles and favicons until clicked or focused with Ctrl+L, Alt+D, or F6.
- Restored the normal tab after navigation, Escape, or clicking the page; kept new tabs ready to type and native search/identity popups usable.
- Made all browsing tabs normal-sized and expanded only the edited tab, preserving neighbour widths and the native scroll/close race fixes.
- Added rounded adaptive tab surfaces and reserved close-button space to prevent hover movement.
- Added native checks for actual tab/page clicks, keyboard switching, and new-tab focus.

## 2026.10.22-22 (v0.2.0-beta.2)

- Install the editable-tab loader directly into the existing Firefox so normal desktop, Start menu, and taskbar shortcuts work.
- Elevate only the loader helper when the Firefox installation directory needs administrator rights; profile selection and theme installation stay with the original user.
- `Install.cmd` opens the configured existing Firefox with the installed profile after successful installation. A separate runtime is available only through explicit `-RuntimeDirectory` selection.
- Require editable-tab runtime setup by default; unsupported Firefox, AutoConfig conflicts, and runtime errors stop installation before replacing the profile theme.
- Keep classic CSS available explicitly with `Install.cmd -ClassicToolbar` and forward command-line options from the CMD launcher.
- Add installer regression coverage for automatic launch and failed setup leaving profile themes untouched.

## 2026.10.21-21 (v0.2.0-beta.1 — Editable Tabs Update)

This is a larger interface update from the 0.1 betas, including the editable-tab implementation developed in v20 below.

- Fixed issue #4: the modern search-engine pill's inner button no longer overflows its shorter host, keeping the icon, engine name, and close control centred.
- Retained native search-engine switching, close behaviour, and theme colours in editable and classic layouts.
- Added installer-backed Firefox regression checks for default/Google/DuckDuckGo controls in normal, maximized, and narrow windows.
- Reserved the default sidebar button in the classic desktop layout so a fresh Firefox profile cannot place tabs over the address field.
- Preserved the layout frame queued after Firefox's native selection scroll, fixing a rapid close/switch race found by Windows CI.
- Normalized Windows 8.3 profile paths before the chrome-directory boundary check, preserving the guard without rejecting valid shortened paths.
- Packaged editable tabs, adaptive 300–260 px selected-tab sizing, compact background tabs, close/switch stability fixes, and the user-local runtime installer as the new beta default.
- Updated setup documentation and release notes to explain the new launcher and compatibility fallback.

## 2026.10.21-20

- Made the selected tab the native address/search field, with native icons, suggestions, default-engine search, and optional `g`/`q` search prefixes.
- Kept the selected field visible, made selected tabs adapt from 300 to 260 px as space fills, and made background tabs shrink from 180 to 88 px.
- Fixed stale geometry after rapid Ctrl+W/T/Tab and width/overflow oscillation using native non-animated tab insertion/removal and stable strip allocation.
- Added an administrator-free user-local Firefox copy, profile launchers, loader updates, diagnostics, and uninstall cleanup.
- Retained adaptive theme variables and the classic CSS fallback for older Firefox, vertical tabs, and detected AutoConfig conflicts. Existing AutoConfig files are preserved.
- Added Windows PowerShell installer and native Firefox integration tests, including private windows, narrow layouts, search routing, adaptive colours, keyboard stress, and disable/reinitialization.

## 2026.09.29-19 (v0.1.0-beta.3)

- Kept Firefox 156's "Not Secure" address-bar label on one line.
- Restored Firefox's native anchoring for notification permission prompts.
- Gave executable-file dialogs an opaque background, removing the dark rectangle seen with MSI downloads.

## 2026.08.21-18

- Restored native window dragging across the real post-tab shadow-scrollbox tail on Firefox 154, including windows that expose `customtitlebar` instead of `tabsintitlebar`.
- Kept tabs, New Tab, overflow buttons, private-window tabs, reordering, and detaching as native no-drag controls.
- Styled Firefox's Add tab to taskbar page action as a compact URL-bar icon aligned with Translate and Bookmark.
- Reserved the actual Downloads, Unified Extensions, and pinned-extension toolbar slots so the overlaid tab strip cannot cover the puzzle icon or extension controls.
- Added live-geometry-backed r7–r9 regression fixtures for tab-tail dragging, taskbar-action styling, and toolbar collision prevention.

## 2026.08.19-17

- Fixed selected-tab styling on Firefox 154 by replacing string-valued pseudo-boolean selectors with boolean tab-state selectors.
- Anchored the active tab background to the tab's selected/visual state as well as the tab-background node.
- Added a Firefox 154 selected-tab regression test.
## 2026.08.03-16

- Added a macOS-inspired middle-click autoscroll puck with separate light, dark, vertical, horizontal, and four-direction artwork.
- Excluded Firefox's autoscroller from generic popup styling so its icon is no longer stripped.
- Expanded native window dragging into empty tab-strip space while keeping tabs, buttons, URL-bar controls, and caption buttons interactive.
- Stabilised Firefox's `movingtab` state so reordering and detaching tabs no longer shifts or duplicates the compact tab-strip UI.
- Reduced the desktop URL-bar-to-first-tab reservation from 510 px to 498 px after visual testing.
- Added static regression coverage for autoscroll assets, popup exclusions, moving-tab geometry, safe drag hit-testing, and the updated desktop spacing.


## 2026.07.28-15

- Preserved the disabled Forward button's layout slot so navigation state changes no longer move the URL bar into the first tab.
- Restored native draggable empty regions in non-maximised Windows Firefox windows.
- Kept the URL-bar popover host constrained to its actual toolbar item.
- Removed the detached right-edge URL-bar outline artefact.
- Retained responsive compact mode, clean tab closing, native Windows caption controls, and Adaptive Tab Bar Color support.

Earlier builds were iterative development versions leading to this first repository-ready release.
