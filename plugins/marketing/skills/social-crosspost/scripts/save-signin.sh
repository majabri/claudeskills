#!/bin/bash
# Saves the sign-in address you copied (from the "can't be reached" page) for Claude to finish.
SKILL_DIR="$(cd "$(dirname "$0")/.." && pwd)"
# data folder: CROSSPOST_DATA_DIR, else ~/.config/social-crosspost (private, not synced), else <skill>/.data
if [ -n "${CROSSPOST_DATA_DIR:-}" ]; then DATA="$CROSSPOST_DATA_DIR"
elif [ -d "$HOME/.config/social-crosspost" ]; then DATA="$HOME/.config/social-crosspost"
else DATA="$SKILL_DIR/.data"; fi
OUT="$DATA/landed_url.txt"
URL="$(pbpaste | tr -d '[:space:]')"
case "$URL" in
  *code=*state=*|*state=*code=*) printf '%s\n' "$URL" > "$OUT"; pbcopy < /dev/null; echo "saved sign-in" ;;
  *) echo "That doesn't look like the sign-in address. In the browser, click the address bar, press Cmd+A then Cmd+C, and run this again." ;;
esac
