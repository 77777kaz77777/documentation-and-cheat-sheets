# Obsidian + GitHub Sync Guide (Flatpak, Deploy Keys)

Sync an Obsidian vault to a private GitHub repo with the Obsidian Git plugin, and open existing documentation repos as vaults. Each repo gets its own SSH deploy key, so a leaked key reaches only that one repo.

---

## Before you start

- **You need:** Obsidian from Flathub (`md.obsidian.Obsidian`), `git` and `openssh` on the host, and a GitHub account.
- **Risk:** Obsidian Git can commit and push automatically. If a vault is also a public docs repo, personal notes saved there get published. Keep notes and docs in **separate vaults**.
- **Way back:** every change below has an undo in [section 10](#10-undo).

Replace these placeholders throughout:

| Placeholder | Example |
| --- | --- |
| `<owner>` | your GitHub username |
| `<notes-repo>` | `obsidian-notes` (private) |
| `<docs-repo>` | an existing documentation repo |
| `<noreply-email>` | `12345678+username@users.noreply.github.com` |

---

## 1. Pick the install type: stay on the Flatpak

| Build | Sandbox | Updates | Git plugin |
| --- | --- | --- | --- |
| **Flatpak (Flathub)**: verified by Obsidian, community maintained | Partial (has home access) | `flatpak update` / GNOME Software / COSMIC Store | Works: bundles `git`, `ssh` and `gh`, and has the `ssh-auth` socket. **No `libsecret` credential helper** |
| AppImage: the only Linux build the Git plugin docs list as supported | None; Obsidian's install docs run it with `--no-sandbox` | Manual | Uses host git and libsecret |
| Snap | `--classic` (no real sandbox), install needs `--dangerous` | Manual | Not supported by the plugin |
| Deb | — | — | Debian/Ubuntu only |

**Use the Flatpak with SSH.** SSH needs only the `ssh-auth` socket, which the Flatpak already has. HTTPS tokens would end up in Git's plain-text `store` helper inside the sandbox, so don't use them.

Check what the sandbox has:

```bash
flatpak info --show-permissions md.obsidian.Obsidian | grep -E 'ssh-auth|filesystems'
flatpak run --command=sh md.obsidian.Obsidian -c 'git --version; echo $SSH_AUTH_SOCK'
```

You should see `ssh-auth`, a git version and `/run/flatpak/ssh-auth`.

---

## 2. Choose how to sign in: deploy keys

| Method | Scope | Where the secret lives (Flatpak) |
| --- | --- | --- |
| **Deploy key (SSH)** | **One repo**, read-only or read-write | Encrypted key file + ssh-agent |
| Fine-grained token (HTTPS) | Selected repos, expires | Plain text (`credential.helper store`) |
| Account SSH key | **Every repo** you can access | Key file + ssh-agent |
| `gh auth login` | Broad `repo` scope | Keyring or plain-text file |

Deploy keys have the smallest scope. GitHub doesn't allow the same deploy key on two repos, so each repo gets its own key and an SSH host alias (section 5).

---

## 3. Back up and update Obsidian

```bash
cp -a ~/.var/app/md.obsidian.Obsidian/config/obsidian ~/obsidian-config-backup-$(date +%F)
flatpak update md.obsidian.Obsidian
```

In Obsidian, go to **Settings → General** and turn off **Automatic updates**. Flathub asks for this because Flatpak handles updates.

Check:

```bash
ls ~/obsidian-config-backup-$(date +%F)/obsidian.json
```

---

## 4. Remove Flatpak permissions you don't need

The Flathub build grants removable drives and a few chat and KDE integrations. None of them are needed to sync with Git:

```bash
flatpak override --user md.obsidian.Obsidian \
  --nofilesystem=/mnt --nofilesystem=/media --nofilesystem=/run/media \
  --nofilesystem=xdg-run/app/com.discordapp.Discord:create \
  --no-talk-name=org.kde.kwalletd6
```

Keep `home` (drag-and-drop needs it, and git needs `~/.ssh` and `~/.gitconfig`) and keep `--socket=ssh-auth`. Overrides take effect the next time Obsidian starts.

Check:

```bash
flatpak override --user --show md.obsidian.Obsidian
```

---

## 5. Create one deploy key per repo

Create the private notes repo on GitHub first (**New repository → Private**, no README).

```bash
ssh-keygen -t ed25519 -f ~/.ssh/gh_<notes-repo> -C "<notes-repo>-deploy-key"
ssh-keygen -t ed25519 -f ~/.ssh/gh_<docs-repo>  -C "<docs-repo>-deploy-key"
```

Set a passphrase when asked. Then, for each repo, open **Settings → Deploy keys → Add deploy key** and paste the matching `.pub` file:

```bash
cat ~/.ssh/gh_<notes-repo>.pub
```

- Notes repo: tick **Allow write access**.
- Docs repos: leave it unticked unless you will edit them from Obsidian.

Add a host alias per key to `~/.ssh/config`:

```text
Host github-<notes-repo>
  HostName github.com
  User git
  IdentityFile ~/.ssh/gh_<notes-repo>
  IdentitiesOnly yes

Host github-<docs-repo>
  HostName github.com
  User git
  IdentityFile ~/.ssh/gh_<docs-repo>
  IdentitiesOnly yes
```

```bash
chmod 600 ~/.ssh/config
ssh-add ~/.ssh/gh_<notes-repo> ~/.ssh/gh_<docs-repo>
```

`IdentitiesOnly yes` stops SSH from offering other keys in the agent, such as your account key.

Check:

```bash
ssh -T github-<notes-repo>
```

You should see `Hi <owner>/<notes-repo>! You've successfully authenticated…`. Because the greeting includes the **repo name**, you know a deploy key was used. If it shows only `Hi <owner>!`, an account key was used instead.

If this is your first connection, compare the host fingerprint with [GitHub's published fingerprints](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/githubs-ssh-key-fingerprints) before you accept it. The plugin can't answer that prompt.

---

## 6. Clone the vaults

```bash
git clone github-<notes-repo>:<owner>/<notes-repo>.git ~/Notes
git -C ~/Notes config user.email "<noreply-email>"
printf '.obsidian/workspace.json\n.obsidian/workspace-mobile.json\n.obsidian/cache\n.trash/\n' >> ~/Notes/.gitignore

git clone github-<docs-repo>:<owner>/<docs-repo>.git ~/Docs/<docs-repo>
```

Already have a clone? Point it at the alias instead:

```bash
git -C <path> remote set-url origin github-<docs-repo>:<owner>/<docs-repo>.git
```

Check:

```bash
git -C ~/Notes remote -v
git -C ~/Docs/<docs-repo> ls-remote origin HEAD
curl -s -o /dev/null -w '%{http_code}\n' https://github.com/<owner>/<notes-repo>
```

The `curl` should print `404`. That means the notes repo isn't public.

In Obsidian, use **Open folder as vault** for `~/Notes` and for each docs folder.

---

## 7. Install Obsidian Git (notes vault only)

1. In the `~/Notes` vault, go to **Settings → Community plugins** and turn off **Restricted mode**.
2. Click **Browse**, search **Git**, and check that the author is **Vinzent** (plugin id `obsidian-git`). Then **Install** and **Enable**.
3. Plugin settings:
   - **Auto commit-and-sync interval:** `10` minutes
   - **Pull on startup:** on
   - **Username / password:** leave empty (SSH is used)

Check:

```bash
grep -E '"(id|author|version)"' ~/Notes/.obsidian/plugins/obsidian-git/manifest.json
```

Then run **Git: Commit-and-sync** from the command palette:

```bash
git -C ~/Notes log origin/HEAD -1 --oneline
```

The newest commit should come from Obsidian.

In **docs vaults**, either don't install the plugin or keep auto-commit and auto-push **off**. Pushing from a docs vault can start CI and site deploys.

---

## 8. Keep plugins and secrets safe

- Community plugins run with Obsidian's full permissions, which include **your whole home folder**. Install only the plugins you need, and keep Restricted mode on in vaults that need none.
- Don't put tokens or passwords in plugin settings. They're stored in plain text in `.obsidian/plugins/*/data.json` and get committed if `.obsidian/` is synced.
- Don't set `credential.helper store`.
- Any process with access to `ssh-auth` can use every key loaded in your agent. Remove the account key while Obsidian runs if you want: `ssh-add -d ~/.ssh/id_ed25519`.
- Rotate a deploy key by deleting it on GitHub and running section 5 again.

Check:

```bash
git config --show-origin --get-all credential.helper
git -C ~/Notes grep -nIE 'ghp_|github_pat_|PRIVATE KEY'
```

Both should print nothing.

---

## 9. Quick reference

```bash
ssh-add ~/.ssh/gh_<notes-repo>                    # after login, if keys aren't loaded
ssh -T github-<notes-repo>                        # test a deploy key
git -C ~/Notes status -sb                         # sync state
flatpak override --user --show md.obsidian.Obsidian
flatpak update md.obsidian.Obsidian
```

---

## 10. Undo

```bash
flatpak override --user --reset md.obsidian.Obsidian         # restore Flathub permissions
git -C <path> remote set-url origin git@github.com:<owner>/<repo>.git
rm ~/.ssh/gh_<repo> ~/.ssh/gh_<repo>.pub                     # then delete the deploy key on GitHub
```

Remove the `Host github-<repo>` blocks from `~/.ssh/config`. To restore Obsidian settings, close Obsidian and copy the backup back to `~/.var/app/md.obsidian.Obsidian/config/obsidian`.

---

## Related guides

- [GitHub Terminal Setup Guide](github-terminal-setup-guide.md)
- [Git Command-Line Guide](git-command-line-guide.md)
- [Git Dotfiles Maintenance Cheat Sheet](git-dotfiles-maintenance-cheat-sheet.md)
