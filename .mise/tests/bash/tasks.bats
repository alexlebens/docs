#!/usr/bin/env bats
# Tests for .mise/tasks/check/*

setup() {
  load 'test_helper/common-setup'
  _common_setup
}

@test "check:links: --help prints usage" {
  run "${MISE_TASKS_DIR}/check/links" --help
  assert_success
  assert_output --partial "Usage: mise run check:links"
}

@test "check:links: fails when site directory does not exist" {
  run "${MISE_TASKS_DIR}/check/links" --site-dir "${BATS_TEST_TMPDIR}/non-existent-site"
  assert_failure
  assert_output --partial "not found"
}

@test "check:links: runs lychee against site directory" {
  local site_dir="${BATS_TEST_TMPDIR}/site"
  mkdir -p "${site_dir}"
  echo "<html></html>" > "${site_dir}/index.html"

  _stub lychee 'echo "lychee args: $*"; exit 0'

  run "${MISE_TASKS_DIR}/check/links" --site-dir "${site_dir}"
  assert_success
  assert_output --partial "All documentation links passed validation!"
}

@test "check:trivy: --help prints usage" {
  run "${MISE_TASKS_DIR}/check/trivy" --help
  assert_success
  assert_output --partial "Usage: mise run check:trivy"
}

@test "check:trivy: fails when target directory does not exist" {
  run "${MISE_TASKS_DIR}/check/trivy" --target "${BATS_TEST_TMPDIR}/non-existent"
  assert_failure
  assert_output --partial "not found"
}

@test "check:trivy: runs trivy fs scan on target directory" {
  local target_dir="${BATS_TEST_TMPDIR}/repo"
  mkdir -p "${target_dir}"

  _stub trivy 'echo "trivy args: $*"; exit 0'

  run "${MISE_TASKS_DIR}/check/trivy" --target "${target_dir}"
  assert_success
  assert_output --partial "Trivy security scan passed!"
}

@test "check:python: --help prints usage" {
  run "${MISE_TASKS_DIR}/check/python" --help
  assert_success
  assert_output --partial "Usage: mise run check:python"
}

@test "check:workflows: --help prints usage" {
  run "${MISE_TASKS_DIR}/check/workflows" --help
  assert_success
  assert_output --partial "Usage: mise run check:workflows"
}

