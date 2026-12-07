---
name: dart-tool-scripts
description: >-
  Moves growing shell logic into `tool/*.dart` scripts run with `dart run` instead of Bash. Use when a GitHub Actions step or repo bootstrap grows branches, loops, JSON, test sharding or macOS versus Linux sed.
metadata:
  docs-verified: "2026-09-28"
---

# Dart tool scripts

Keep Bash/Make for single commands: `dart format .`, `dart analyze`, `flutter test`.

The moment the script has branches, JSON, sharding, or portable path logic, put it in `tool/<name>.dart` and run `dart run tool/<name>.dart`.

## Rules

1. Parse args in Dart (`package:args`), not `shift` / positional bash.
2. Prefer calling Dart APIs over shelling out (typed config, e.g. ffigen `FfiGenerator(...)`).
3. Use `dart:io` `Platform.isWindows` and `package:path`. Never assume GNU `sed`.
4. Package authors: export a function main so other CLIs can import it without spawning a process.
5. Don't rewrite `flutter test` itself. Wrap selection, sharding, and coverage around it.
6. `dart run` from a Flutter repo needs an SDK constraint the CI image actually has.

## CI sharding

```yaml
strategy:
  matrix: { shard: [0, 1, 2] }
steps:
  - uses: dart-lang/setup-dart@2286a0c042b44434fe26d292bbce8d34f7ec662b # v1.8.2
  - run: dart run tool/shard_tests.dart --index ${{ matrix.shard }} --total 3
```

Pin every third-party action to a full commit SHA with the version in a comment, because a tag can be moved to a different commit.

Where a Flutter package already runs `very_good test` and is on Dart 3.13 or later with very_good_cli 1.6.0 or later, use its `--shard-index` (1-based) and `--total-shards` flags in the matrix before writing a script.
Keep a custom `tool/shard_tests.dart` only for the cases the flags refuse, which are `--no-optimization`, `--platform`, `--update-goldens`, named test files and `--min-coverage`.

`flutter test --total-shards` and `dart test --total-shards` split by test case, or by file with `dart test --shard-by-suite` (read in the dart-lang/test README, not run), and neither balances by run time.
When one shard runs much longer than the others, record per-file times with `flutter test --file-reporter json:<path>` on the default branch, and let `tool/shard_tests.dart` pack files into shards by recorded time, longest first.
Treat the JSON reporter's per-file time as a relative weight only, because `time` is milliseconds since the runner started for each event and the times overlap under concurrency.
Refresh the recorded times on each default-branch run, and treat a file with no recorded time as the median, so new tests do not all land in one shard (inference).
`flutter test` sets no `-j` default and package:test uses half the processors, so keep shards times `-j` at or under the core count the runners share, and try a higher `-j` on one job before adding shards.

A 10-line bash pipe is still fine. This skill starts when the script has branches.

## Test selection on pull requests

Shard by time and tune `-j` first.
If a repository still adds pull-request selection, these conditions apply.
The method is reported for a JavaScript test runner (Vitest `--changed` against the merge base), and the Dart mapping below is inference, not built or run here.

The full suite must still run before or as a change reaches the default branch, and selection is faster feedback only.
A repository owned by a personal account has no merge queue, so it runs the full suite on `push` to the default branch and on a nightly `schedule`.
`flutter test` and `dart test` have no diff-based selection, so a selection script maps each changed `lib/` file to the test files that import it, directly or through other files.
Fail closed: any changed file the script cannot map forces a full run.
Force a full run when a change touches anything tests do not import:

- `pubspec.yaml`, `pubspec.lock`, `analysis_options.yaml`, `build.yaml`, `dart_test.yaml` and `test/flutter_test_config.dart`.
- Non-test files under `test/`, such as helpers and goldens.
- Generated files such as `*.g.dart` and `*.freezed.dart`, localization `.arb` files, fixtures and assets.
- `ios/` and `android/`, and the SDK version pin.
- The CI workflow itself.

Always run repo-wide rule tests, such as import-boundary or file-size checks, because no import edge leads to them.
Then prove the selection can fail: make a breaking change in a file the selection must cover, push it on a throwaway branch, and confirm the run goes red.

## Sources

- <https://lazebny.io/i-stopped-writing-bash-scripts/>
- <https://dart.dev/tools/dart-run>
- <https://pub.dev/packages/args>
- <https://pub.dev/packages/ffigen>
- <https://github.com/dart-lang/setup-dart>
- <https://github.com/dart-lang/test>
