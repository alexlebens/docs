# ==============================================================================
# Mise Docs Scripts Tab Completion (Zsh)
#
# Provides tab completion for:
#   - mise run sync:docs [app-name...]
#   - mise run check:python [file...]
#   - mise run -C ~/projects/docs <task> (or mrd <task>)
#
# Features:
#   - Dynamic application discovery from docs/Applications/<cluster>/ and sibling
#     infrastructure/clusters/<cluster>/helm/
#   - Pluggable hook registration with _mise_task_arg_completers so multiple
#     repositories can register task argument completions independently
#
# Usage:
#   Add to ~/.zshrc:
#     source "$HOME/projects/docs/.mise/completion.zsh"
# ==============================================================================

# Ensure zsh completion engine is initialized
if ! whence compdef >/dev/null 2>&1; then
  autoload -Uz compinit && compinit
fi

# Discover application names in docs (and sibling infrastructure helm charts)
_docs_get_apps() {
  local cluster="${CLUSTER:-cl01tl}"
  local docs_root="${MISE_PROJECT_ROOT:-$HOME/projects/docs}"
  if [[ ! -d "$docs_root/docs/Applications" ]] && [[ -d "$HOME/projects/docs/docs/Applications" ]]; then
    docs_root="$HOME/projects/docs"
  fi

  local -a apps=()
  if [[ -d "$docs_root/docs/Applications/$cluster" ]]; then
    apps+=(${(f)"$(find "$docs_root/docs/Applications/$cluster" -maxdepth 1 -name '*.md' ! -name 'index.md' -exec basename '{}' .md ';' 2>/dev/null)"})
  fi
  if [[ -d "$docs_root/../infrastructure/clusters/$cluster/helm" ]]; then
    apps+=(${(f)"$(find "$docs_root/../infrastructure/clusters/$cluster/helm" -mindepth 1 -maxdepth 1 -type d -exec test -f '{}/Chart.yaml' ';' -exec basename '{}' ';' 2>/dev/null)"})
  fi

  if (( ${#apps[@]} > 0 )); then
    printf "%s\n" "${(@u)apps}" | sort
  fi
}

_docs_apps_tag() {
  local -a apps
  apps=(${(f)"$(_docs_get_apps)"})
  if (( ${#apps[@]} > 0 )); then
    _describe 'documentation application' apps
  fi
}

_docs_sync_docs_arg() {
  _arguments '*:application:_docs_apps_tag'
}

compdef _docs_sync_docs_arg .mise/tasks/sync/docs

# ── Mise Task Arguments Completion ──────────────────────────────────────────
# Registers docs task argument completion hook with the shared _mise wrapper
if whence _mise >/dev/null 2>&1; then
  typeset -ga _mise_task_arg_completers
  _docs_mise_task_args() {
    case "$1" in
      sync:docs)
        _docs_apps_tag && return 0
        ;;
      check:python)
        _files -g "*.py" && return 0
        ;;
    esac
    return 1
  }
  (( ${_mise_task_arg_completers[(Ie)_docs_mise_task_args]} == 0 )) && _mise_task_arg_completers+=(_docs_mise_task_args)

  if ! whence _mise_with_task_args >/dev/null 2>&1; then
    _mise_with_task_args() {
      if [[ "${words[1]}" == "mise" ]]; then
        local i=2
        local subcmd=""
        local task=""
        while (( i < CURRENT )); do
          case "${words[i]}" in
            -C|--cd)
              (( i += 2 ))
              continue
              ;;
            -C=*|--cd=*)
              (( i++ ))
              continue
              ;;
            -*)
              (( i++ ))
              continue
              ;;
            run|r)
              if [[ -z "$subcmd" ]]; then
                subcmd="${words[i]}"
                (( i++ ))
                continue
              fi
              ;;
          esac
          if [[ -n "$subcmd" && -z "$task" ]]; then
            task="${words[i]}"
            break
          fi
          (( i++ ))
        done

        if [[ -n "$task" ]]; then
          local hook
          for hook in "${_mise_task_arg_completers[@]}"; do
            "$hook" "$task" && return 0
          done
        fi
      fi
      _mise "$@"
    }
    compdef _mise_with_task_args mise
  fi
fi

