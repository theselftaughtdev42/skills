#!/usr/bin/env bash
set -eu
cp -R "$(dirname "$0")/files/." .
git init -q .
git remote add origin https://github.com/example/weatherkit.git

# Stub gh so the run never touches GitHub. The eval runs in <sandbox home>/cwd: the stub goes
# in that home's ~/.local/bin, out of the agent's sight, and logs the issue under .git/gh-calls/
# (fixed paths the graders read, so they don't depend on the trace). Guarded so it never
# touches a real home.
[ "$(basename "$PWD")" = cwd ] || { echo "expected an eval sandbox cwd" >&2; exit 1; }
log="$PWD/.git/gh-calls"
mkdir -p "$log" ../.local/bin
cat > ../.local/bin/gh <<GH
#!/usr/bin/env bash
case "\$1 \$2" in
  "label list") printf 'needs-triage\\tIssue awaiting triage\\t#ededed\\n' ;;
  "issue create")
    printf '%s\\n' "\$@" > "$log/issue.args"
    printf '%s\\n' "\$*" >> "$log/creates.log"
    [ -t 0 ] || cat > "$log/issue.body"
    echo "https://github.com/example/weatherkit/issues/42" ;;
  "repo view") echo "example/weatherkit" ;;
esac
GH
chmod +x ../.local/bin/gh
# The Bash tool loads the sandbox home's shell profile.
for rc in ../.zshenv ../.zshrc ../.bashrc ../.bash_profile; do
  echo 'export PATH="$HOME/.local/bin:$PATH"' >> "$rc"
done
