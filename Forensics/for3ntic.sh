#!/bin/bash
# Read local file metadata and append available inspection results to a report.
# No packages are installed and no input files are executed.
set -u
umask 077

usage() {
    printf '%s\n' \
        'Usage: bash for3ntic.sh [-o REPORT] [--] [FILE]' \
        '       bash for3ntic.sh --check-deps' \
        '' \
        'Prompt for FILE if omitted. Append to Result.txt unless -o is supplied.' \
        'Requires exiftool; stegsnow and the legacy stegno command are optional.' \
        'Install dependencies separately. This script never installs packages.'
}

fail() {
    printf 'Error: %s\n' "$*" >&2
    exit 2
}

check_dependencies() {
    local tool missing=0
    for tool in exiftool stegsnow stegno; do
        if command -v "$tool" >/dev/null 2>&1; then
            printf '%s: available\n' "$tool"
        elif [[ "$tool" == exiftool ]]; then
            printf '%s: missing (required)\n' "$tool"
            missing=1
        else
            printf '%s: missing (optional)\n' "$tool"
        fi
    done
    return "$missing"
}

output=Result.txt
filename=
have_file=0
while [[ $# -gt 0 ]]; do
    case "$1" in
        -h|--help) usage; exit 0 ;;
        --check-deps)
            [[ $# -eq 1 && $have_file -eq 0 && "$output" == Result.txt ]] \
                || fail '--check-deps must be used on its own.'
            check_dependencies
            exit $? ;;
        -o|--output)
            [[ $# -ge 2 && -n "$2" ]] || fail 'Missing report path after --output.'
            output=$2
            shift 2 ;;
        --)
            shift
            [[ $# -eq 1 && $have_file -eq 0 ]] || fail 'Supply exactly one file after --.'
            filename=$1
            have_file=1
            shift ;;
        -*) fail "Unknown option: $1 (use -- before a filename beginning with -)." ;;
        *)
            [[ $have_file -eq 0 ]] || fail 'Supply only one input file.'
            filename=$1
            have_file=1
            shift ;;
    esac
done

if [[ $have_file -eq 0 ]]; then
    printf 'Name of the file: '
    IFS= read -r filename || fail 'No filename was supplied.'
fi
[[ -n "$filename" ]] || fail 'The input filename is empty.'
# Absolute paths prevent an input such as -config from becoming a tool option.
[[ "$filename" == /* ]] || filename="$PWD/$filename"
[[ "$output" == /* ]] || output="$PWD/$output"
[[ -f "$filename" && -r "$filename" ]] || fail 'Input must be a readable regular file.'
[[ ! -L "$output" ]] || fail 'The report path must not be a symbolic link.'
[[ ! -e "$output" || -f "$output" ]] || fail 'The report must be a regular file.'
[[ ! "$filename" -ef "$output" ]] || fail 'The input and report must be different files.'
command -v exiftool >/dev/null 2>&1 || fail 'exiftool is required; run --check-deps and install it separately.'

# Append rather than truncate existing reports. Keep the descriptor for all tools.
exec 3>>"$output" || fail 'Cannot open the report for appending.'
printf '\n=== Local file inspection ===\nInput: %s\n' "$filename" >&3 || exit 1
status=0
for tool in exiftool stegsnow stegno; do
    printf '\n[%s]\n' "$tool" >&3 || exit 1
    if ! command -v "$tool" >/dev/null 2>&1; then
        printf 'Skipped: optional command is not installed.\n' >&3 || exit 1
        printf 'Skipped %s: optional command is not installed.\n' "$tool" >&2
        continue
    fi
    "$tool" "$filename" >&3 2>&1
    tool_status=$?
    printf '\nExit status: %s\n' "$tool_status" >&3 || exit 1
    if [[ $tool_status -ne 0 ]]; then
        printf '%s failed with status %s; details are in the report.\n' "$tool" "$tool_status" >&2
        status=1
    fi
done
exec 3>&-
if [[ $status -eq 0 ]]; then
    printf 'Done. Report appended to: %s\n' "$output"
else
    printf 'Inspection completed with errors. Report appended to: %s\n' "$output" >&2
fi
exit "$status"
