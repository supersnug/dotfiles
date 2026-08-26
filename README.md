# Dotfiles

Personal configuration managed with [chezmoi](https://www.chezmoi.io/).

## Bootstrap

Chezmoi is configured to use `~/Projects/dotfiles` instead of its default
source directory.

```sh
mkdir -p ~/Projects
chezmoi init --ssh --source ~/Projects/dotfiles supersnug/dotfiles
chezmoi diff
chezmoi apply
```

Review `chezmoi diff` before the first apply on an existing machine.

## Daily workflow

Capture and publish a local change:

```sh
chezmoi re-add ~/.config/opencode/opencode.jsonc
chezmoi diff
chezmoi git status
chezmoi git add .
chezmoi git commit -m "Update OpenCode configuration"
chezmoi git push
```

Pull and review changes before applying them:

```sh
chezmoi update --apply=false
chezmoi diff
chezmoi apply
```

## Ownership boundaries

- Noctalia owns generated application theme files.
- Neovim remains managed by `supersnug/lazyvim-config`.
- SSH files, credentials, runtime state, and dependencies are not tracked.
- OpenCode's local `service.json` is never tracked.
