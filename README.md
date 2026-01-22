# PingVoice TTS Hooks for Claude Code

Add voice feedback to your Claude Code sessions! This project provides ready-to-use hooks that integrate [PingVoice](https://pingvoice.com) TTS (Text-to-Speech) into Claude Code, giving you audio notifications for session events and task completions.

## Features

- **Session Greeting** - Hear a personalized welcome when you start a Claude Code session
- **Input Notifications** - Get audio alerts when Claude needs your input
- **Subagent Completion** - Know when background tasks finish without watching the terminal
- **Task Summaries** - Claude announces what it accomplished after completing work (via output style)

Audio plays through your browser via the PingVoice Dashboard - no local TTS engine required!

## Prerequisites

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) installed and configured
- [uv](https://docs.astral.sh/uv/) - Python package manager (handles dependencies automatically)
- A [PingVoice](https://pingvoice.com) account with an API key

## Quick Start

### 1. Copy the `.claude` Directory

Copy the entire `.claude` directory from this repository to your project root:

```bash
cp -r .claude /path/to/your/project/
```

Or to set it up globally for all projects, copy to your home directory:

```bash
cp -r .claude ~/
```

### 2. Create Your `.env` File

Create a `.env` file in the same location as the `.claude` directory:

```bash
# Required - Get your API key from the PingVoice Dashboard
PINGVOICE_API_KEY=your_api_key_here

# Optional - Override if your PingVoice API is hosted elsewhere
# PINGVOICE_API_URL=http://localhost/api/tts
```

### 3. Replace `_USER_NAME_` with Your Name

The hooks and output style use `_USER_NAME_` as a placeholder. Replace it with your actual name:

**Files to update:**

| File | Find | Replace with |
|------|------|--------------|
| `.claude/hooks/session_start.py` | `_USER_NAME_` | Your name |
| `.claude/hooks/notification.py` | `_USER_NAME_` | Your name |
| `.claude/output-styles/tts-summary.md` | `_USER_NAME_` | Your name |

Quick replace with sed (replace `YourName` with your actual name):

```bash
# From your project root
find .claude -type f \( -name "*.py" -o -name "*.md" \) -exec sed -i 's/_USER_NAME_/YourName/g' {} +
```

### 4. Start Claude Code

Launch Claude Code in your project directory. You should hear a greeting!

```bash
claude
```

## How It Works

```
Claude Code Event (e.g., session start)
         ↓
Hook triggers (defined in settings.json)
         ↓
Python script sends message to PingVoice API
         ↓
API queues the audio (responds with 202 Accepted)
         ↓
Audio plays in your browser via WebSocket
```

The system uses a **fire-and-forget** design - scripts send the TTS request and exit immediately, so they never block Claude Code.

## Configuration Reference

### Directory Structure

```
.claude/
├── settings.json              # Hook registration and permissions
├── hooks/
│   ├── session_start.py       # Greeting when session begins
│   ├── notification.py        # Alert when input is needed
│   ├── subagent_stop.py       # Announcement when subagent completes
│   └── utils/
│       └── api_tts.py         # Core TTS API client
└── output-styles/
    └── tts-summary.md         # Makes Claude announce task completions
```

### settings.json

The main configuration file that:
- **Registers hooks** with Claude Code's hook system
- **Sets permissions** to allow `uv run` commands
- **Activates the output style** for task completion announcements

```json
{
  "permissions": {
    "allow": ["Bash(uv run:*)"]
  },
  "hooks": {
    "SessionStart": [...],
    "Notification": [...],
    "SubagentStop": [...]
  },
  "outputStyle": "TTS Summary"
}
```

### Environment Variables

| Variable | Required | Default | Description |
|----------|----------|---------|-------------|
| `PINGVOICE_API_KEY` | Yes | - | Your API authentication token |
| `PINGVOICE_API_URL` | No | `http://localhost/api/tts` | TTS API endpoint URL |

## Customization

### Changing TTS Messages

Edit the message strings in the hook scripts:

- **Session greeting**: `.claude/hooks/session_start.py` (line 20)
- **Input notification**: `.claude/hooks/notification.py` (line 20)
- **Subagent completion**: `.claude/hooks/subagent_stop.py` (line 20)

### Adding New Hooks

1. Create a new Python script in `.claude/hooks/`
2. Follow the pattern of existing scripts (consume stdin, call api_tts.py)
3. Register the hook in `.claude/settings.json`

Available hook events:
- `SessionStart` - When a session begins
- `Notification` - When user input is needed
- `SubagentStop` - When a subagent task completes
- `Stop` - When Claude stops generating
- `PreToolUse` / `PostToolUse` - Before/after tool execution
- `UserPromptSubmit` - When user submits a prompt

### Disabling Features

- **Disable specific hooks**: Remove the corresponding entry from `settings.json`
- **Disable task summaries**: Remove `"outputStyle": "TTS Summary"` from `settings.json`
- **Disable all TTS**: Remove the entire `.claude` directory

## Troubleshooting

### No Audio Playing

1. **Check your API key** - Ensure `PINGVOICE_API_KEY` is set correctly in `.env`
2. **Open the PingVoice Dashboard** - Audio plays in the browser, make sure the dashboard tab is open
3. **Check the API URL** - If self-hosting, verify `PINGVOICE_API_URL` is correct
4. **Test manually**:
   ```bash
   uv run .claude/hooks/utils/api_tts.py "Test message"
   ```

### "PINGVOICE_API_KEY not set" Error

Create a `.env` file in your project root (same level as `.claude/`):

```bash
PINGVOICE_API_KEY=your_api_key_here
```

### "Rate limit exceeded" Error

PingVoice has a rate limit of 10 requests per minute. If you're hitting this limit, consider:
- Disabling some hooks (e.g., `SubagentStop` if using many subagents)
- Spacing out your Claude Code sessions

### Hooks Not Firing

1. Ensure `.claude/settings.json` exists and has the hook configuration
2. Check that `"permissions": { "allow": ["Bash(uv run:*)"] }` is present
3. Verify uv is installed: `uv --version`

### Task Summary Not Announcing

The output style requires Claude to execute a Bash command. If summaries aren't working:
1. Verify the output style is active: check `"outputStyle": "TTS Summary"` in settings.json
2. Make sure you replaced `_USER_NAME_` in `.claude/output-styles/tts-summary.md`

## Acknowledgments

The TTS summary output style was inspired by [claude-code-hooks-mastery](https://github.com/disler/claude-code-hooks-mastery) by [@disler](https://github.com/disler).

## License

MIT License - Feel free to modify and share!
