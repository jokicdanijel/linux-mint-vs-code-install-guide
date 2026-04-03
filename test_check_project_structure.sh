#!/usr/bin/env bash

# test_check_project_structure.sh
# Tests for check_project_structure.sh

set -e

SCRIPT="./check_project_structure.sh"

pass() { echo "✅ $1"; }
fail() { echo "❌ $1"; exit 1; }

run_test() {
    local test_name="$1"
    shift
    local setup_func="$1"
    shift
    local expect_success="$1"
    shift

    TMPDIR=$(mktemp -d)
    cp "$SCRIPT" "$TMPDIR/"
    cd "$TMPDIR"

    eval "$setup_func"

    output=$("./check_project_structure.sh" 2>&1) && status=0 || status=$?

    if [[ "$expect_success" == "success" && $status -eq 0 && "$output" == *"✅ Projektstruktur korrekt"* ]]; then
        pass "$test_name"
    elif [[ "$expect_success" == "fail" && $status -eq 2 && "$output" == *"❌ Fehler:"* ]]; then
        pass "$test_name"
    else
        echo "$output"
        fail "$test_name"
    fi

    cd - >/dev/null
    rm -rf "$TMPDIR"
}

setup_correct_dirs() {
    mkdir dashboard dokumentation
}

setup_missing_dir() {
    mkdir dashboard
}

setup_extra_dir() {
    mkdir dashboard dokumentation extra
}

setup_wrong_names() {
    mkdir dash dokumentation
}

setup_files_in_root() {
    mkdir dashboard dokumentation
    touch foo.txt
}

# Run tests
run_test "Correct structure" setup_correct_dirs success
run_test "Missing directory" setup_missing_dir fail
run_test "Extra directory" setup_extra_dir fail
run_test "Wrong directory name" setup_wrong_names fail
run_test "Files in root (should pass)" setup_files_in_root success

echo "All tests completed."