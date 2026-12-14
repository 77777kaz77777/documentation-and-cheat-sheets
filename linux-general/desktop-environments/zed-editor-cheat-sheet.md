# Zed Editor Keyboard Shortcuts Cheat Sheet

Default keyboard shortcuts for the Zed code editor on Linux and macOS.

## Before you start

- No special privileges needed, and nothing here changes your system.
- These are Zed's default bindings. A custom keymap or a base keymap other than the default can change them.
- Forgot a shortcut? Open the command palette and type what you want to do.

## 1. Files and windows

| Action                  | Linux                             | macOS               |
| :---------------------- | :-------------------------------- | :------------------ |
| **Command palette**     | `Ctrl+Shift+P`                    | `Cmd+Shift+P`       |
| **Find file**           | `Ctrl+P`                          | `Cmd+P`             |
| **Open folder**         | `Ctrl+K Ctrl+O`                   | `Cmd+O`             |
| **New file**            | `Ctrl+N`                          | `Cmd+N`             |
| **New window**          | `Ctrl+Shift+N`                    | `Cmd+Shift+N`       |
| **Close tab**           | `Ctrl+W`                          | `Cmd+W`             |
| **Reopen closed tab**   | `Ctrl+Shift+T`                    | `Cmd+Shift+T`       |
| **Previous / next tab** | `Ctrl+PageUp` / `Ctrl+PageDown`   | `Cmd+{` / `Cmd+}`   |

## 2. Editing

| Action                               | Linux                        | macOS                    |
| :----------------------------------- | :--------------------------- | :----------------------- |
| **Select next match (multi-cursor)** | `Ctrl+D`                     | `Cmd+D`                  |
| **Select all matches**               | `Ctrl+Shift+L`               | `Cmd+Shift+L`            |
| **Add cursor above / below**         | `Shift+Alt+Up` / `Down`      | `Cmd+Option+Up` / `Down` |
| **Move line**                        | `Alt+Up` / `Down`            | `Option+Up` / `Down`     |
| **Duplicate line**                   | `Ctrl+Alt+Shift+Up` / `Down` | `Option+Shift+Up` / `Down` |
| **Delete line**                      | `Ctrl+Shift+K`               | `Cmd+Shift+K`            |
| **Toggle comment**                   | `Ctrl+/`                     | `Cmd+/`                  |
| **Format document**                  | `Ctrl+Shift+I`               | `Cmd+Shift+I`            |

## 3. Search and code navigation

| Action                        | Linux                     | macOS                   |
| :---------------------------- | :------------------------ | :---------------------- |
| **Find in file**              | `Ctrl+F`                  | `Cmd+F`                 |
| **Replace in file**           | `Ctrl+H`                  | Command palette         |
| **Search project**            | `Ctrl+Shift+F`            | `Cmd+Shift+F`           |
| **Go to line**                | `Ctrl+G`                  | `Ctrl+G`                |
| **Symbols in file / project** | `Ctrl+Shift+O` / `Ctrl+T` | `Cmd+Shift+O` / `Cmd+T` |
| **Go to definition**          | `F12`                     | `F12`                   |
| **Find all references**       | `Alt+Shift+F12`           | `Option+Shift+F12`      |
| **Rename symbol**             | `F2`                      | `F2`                    |
| **Code actions**              | `Ctrl+.`                  | `Cmd+.`                 |
| **Next diagnostic**           | `F8`                      | `F8`                    |
| **All diagnostics**           | `Ctrl+Shift+M`            | `Cmd+Shift+M`           |

## 4. Panels and settings

| Action                         | Linux                                | macOS                             |
| :----------------------------- | :----------------------------------- | :-------------------------------- |
| **Left / bottom / right dock** | `Ctrl+B` / `Ctrl+J` / `Ctrl+Alt+B`   | `Cmd+B` / `Cmd+J` / `Cmd+Option+B` |
| **Terminal**                   | ``Ctrl+` ``                          | ``Ctrl+` ``                       |
| **Project panel**              | `Ctrl+Shift+E`                       | `Cmd+Shift+E`                     |
| **Git panel**                  | `Ctrl+Shift+G`                       | `Ctrl+Shift+G`                    |
| **Agent panel**                | `Ctrl+?`                             | `Cmd+?`                           |
| **Split right**                | `Ctrl+\`                             | `Cmd+\`                           |
| **Markdown preview**           | `Ctrl+Shift+V`                       | `Cmd+Shift+V`                     |
| **Settings**                   | `Ctrl+,`                             | `Cmd+,`                           |
| **Keymap editor**              | `Ctrl+K Ctrl+S`                      | `Cmd+K Cmd+S`                     |
| **Theme picker**               | `Ctrl+K Ctrl+T`                      | `Cmd+K Cmd+T`                     |
| **Extensions**                 | `Ctrl+Shift+X`                       | `Cmd+Shift+X`                     |

## 5. Get back to the Welcome page

Close all tabs in the center pane, or run **Welcome** from the command palette.

## Quick reference

```text
                    Linux            macOS
Command palette     Ctrl+Shift+P     Cmd+Shift+P
Find file           Ctrl+P           Cmd+P
Search project      Ctrl+Shift+F     Cmd+Shift+F
Terminal            Ctrl+`           Ctrl+`
Settings            Ctrl+,           Cmd+,
```

Sources: Zed's [getting started guide](https://zed.dev/docs/getting-started) and its default [Linux](https://github.com/zed-industries/zed/blob/main/assets/keymaps/default-linux.json) and [macOS](https://github.com/zed-industries/zed/blob/main/assets/keymaps/default-macos.json) keymaps.

## Related guides

- [Must-know keyboard shortcuts for Sublime Text on Linux](sublime-text-linux-shortcuts.md)
- [Alacritty Keybindings Cheat Sheet](alacritty-keybindings-cheat-sheet.md)
- [Core commands for Vi and Vim](../commands-and-shell/vim-vi-editor-cheat-sheet.md)
