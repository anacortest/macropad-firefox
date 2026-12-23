# Firefox profile for Macro Deck

[![Donate with PayPal](https://img.shields.io/badge/Donate-PayPal-003087?logo=paypal&logoColor=white)](https://www.paypal.com/donate/?hosted_button_id=B9X7MVK25XRS6)

This optional profile adds Firefox navigation, tabs, search, downloads, history, bookmarks, Reader View, private browsing and page zoom. It includes five persistent tab shortcuts and a Tabs submenu. It uses keyboard shortcuts only.

## Install

Build with `python3 build.py` or use the prebuilt `firefox.macrodeck`. Open **Macro Deck → Settings → Open editor → Exchange → Import profile**, select the file and review the shortcuts before choosing **Trust and install**. Choose **Automatic** in the profile selector, then focus Firefox.

With a running Macro Deck daemon you can also review and install from a terminal.

```sh
macro-deckctl import-profile firefox.macrodeck
macro-deckctl import-profile firefox.macrodeck --approve
```

The preview command intentionally exits without installing. If Firefox is already listed in Profiles, your existing copy continues working. Export any edits before removing an older copy. Remove global shortcuts targeting that profile before deleting it. Import rejects duplicate IDs.

## Usage

The profile recognizes Firefox and org.mozilla.firefox desktop IDs and application classes. For other builds, inspect `macro-deckctl inspect-window` and add a rule in Profiles. Manually selecting a profile locks it until you choose Automatic. Focus the intended window before sending keys.

Ctrl+T opens a tab. Ctrl+Tab and Ctrl+Shift+Tab cycle tabs. Ctrl+W closes the current unpinned tab and Ctrl+Shift+T reopens it. Closing the last tab can close the window. Reader View uses Ctrl+Alt+R on supported pages.

## Development

Edit manifest.json for the toolbar and application identifiers, and profile.json for panels and matching rules. Keep the two sets of identifiers in sync. Run `python3 test.py` with macro-deckd and macro-deckctl on PATH. The test uses an isolated mock daemon and does not change your desktop configuration.

## License

This profile and its build and test scripts can be redistributed and modified under the [GNU General Public License](LICENSE), version 3 or any later version (`GPL-3.0-or-later`).
