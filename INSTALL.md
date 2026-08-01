# Install clean-code

<details>
<summary><strong>Claude Code</strong></summary>

### Install

```bash
claude plugin marketplace add cskwork/clean-code
claude plugin install clean-code@clean-code
```

Type `/clean-code`.

### Verify

```bash
claude plugin list
```

### Update

```bash
claude plugin marketplace update clean-code
```

### Uninstall

```bash
claude plugin uninstall clean-code
claude plugin marketplace remove clean-code
```

</details>

<details>
<summary><strong>Codex</strong></summary>

### Install

```bash
codex plugin marketplace add cskwork/clean-code --ref main
codex plugin add clean-code@clean-code
```

Type `$clean-code`.

### Verify

```bash
codex plugin list
```

### Uninstall

```bash
codex plugin remove clean-code
codex plugin marketplace remove clean-code
```

</details>

<details>
<summary><strong>Gemini CLI</strong></summary>

### Install (extension, always-on)

```bash
gemini extensions install https://github.com/cskwork/clean-code
```

### Install (command, opt-in)

```bash
mkdir -p ~/.gemini/commands
curl -fsSL https://raw.githubusercontent.com/cskwork/clean-code/main/skills/clean-code/agents/gemini.toml \
  -o ~/.gemini/commands/clean-code.toml
```

Type `/clean-code` in a new session.

### Verify

```bash
gemini extensions list
```

### Uninstall

```bash
gemini extensions uninstall clean-code
```

</details>

<details>
<summary><strong>Cursor, OpenCode, Amp, and other agent-skills harnesses</strong></summary>

### Install

```bash
npx skills add cskwork/clean-code
npx skills add cskwork/clean-code -g
```

Type `/clean-code` in a new agent chat.

### Verify

```bash
npx skills list
```

### Update

```bash
npx skills update clean-code
```

### Uninstall

```bash
npx skills remove clean-code
```

</details>

<details>
<summary><strong>Antigravity (agy)</strong></summary>

### Install

```bash
agy plugin install https://github.com/cskwork/clean-code
```

### Verify

```bash
agy plugin list
```

### Uninstall

```bash
agy plugin uninstall clean-code
```

</details>
