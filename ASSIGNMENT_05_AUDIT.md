# Assignment #05 — Software Engineering Audit

## 1. Baseline and project context

**Project:** Smart Campus Room Availability Checker  
**Language/runtime:** Python; baseline environment observed during this audit: Python 3.13.5.  
**Input:** `final version.zip` supplied for this assignment. The archive contains source files but no `.git` directory or commit history. Therefore, a historical commit hash and a repository-hosted baseline cannot be verified. The original archive is retained separately as the baseline snapshot.

### Baseline commands and observed results

| Command | Baseline result |
|---|---|
| `python --version` | Python 3.13.5 |
| `python -m unittest -v test_booking.py` | Failed: `ModuleNotFoundError: No module named 'test_booking'` |
| `python -m unittest discover -v` | `Ran 0 tests`; discovery found no tests |
| `python -m py_compile booking.py catalog.py models.py presentation.py rules.py services.py` | Exit code 0 |

The test source was named `test.booking.py`, while the README documented `test_booking.py`. A temporary copy renamed to `test_booking.py` ran all 19 existing tests successfully before changes. This isolates the baseline test failure to test discovery/naming rather than failing test assertions.

## 2. Acceptance criteria

The following criteria are based on the existing implementation and tests:

- **AC1 — Time validation:** `now` must be between 0 and 1439; requested interval must satisfy `0 <= start < end <= 1440`; start must be strictly later than `now`.
- **AC2 — Duration:** booking duration must not exceed 120 minutes; exactly 120 minutes is allowed.
- **AC3 — Room status:** a blocked room cannot be booked.
- **AC4 — Conflicts:** overlapping intervals are rejected; bookings whose endpoints touch are allowed.
- **AC5 — Integrity:** availability validation must not mutate the supplied existing-bookings list.
- **F1–F5 — Room features:** capacity filtering, equipment filtering, exclusion of blocked rooms, empty-result presentation, and room-specific availability/unknown-room handling must work as covered by the test suite.

## 3. Evidence-based findings

| ID | Category | Finding and evidence | Status |
|---|---|---|---|
| F-01 | Testing / reliability | Test file is `test.booking.py`; README and standard unittest module invocation expect `test_booking.py`. Baseline test command fails to import the module and discovery runs zero tests. | Confirmed |
| F-02 | Maintainability | `booking.py` contains its own `Room`, catalog, filtering, availability and booking-rule implementations, while equivalent canonical implementations exist in `models.py`, `catalog.py`, `services.py`, and `rules.py`. This creates two sources of truth. | Confirmed |
| F-03 | Documentation | README project tree and test instructions did not accurately match the supplied archive's test filename/path. | Confirmed |
| F-04 | Security / privacy | Current catalog contains fictional room data only; no authentication or persistence exists. If real occupancy or identifiable booking data is added later, access control and privacy controls will be required. | Plausible future risk; not an existing exposure |
| F-05 | Operational readiness | No CI configuration, dependency lockfile, deployment configuration, or production integration is present in the supplied archive. The app is a local, standard-library prototype. | Confirmed absence; impact depends on intended deployment |

No secrets, credentials, external network calls, or production deployment configuration were found in the supplied files.

## 4. Risk register

Scoring: likelihood 1–3 × impact 1–3; higher score means higher priority.

| ID | Cause → event → consequence | Component | L | I | Score | Mitigation / owner | Verification / residual risk |
|---|---|---|---:|---:|---:|---|---|
| F-01 | Nonstandard test filename → test runner misses suite → regressions may pass unnoticed | `test.booking.py`, README | 3 | 3 | 9 | Rename to `test_booking.py`; owner: maintainer | Run named and discovery test commands. Residual: test quality still depends on coverage. |
| F-02 | Duplicate business logic → implementations drift → callers may receive inconsistent booking decisions | `booking.py`, `rules.py`, `services.py`, `models.py` | 2 | 3 | 6 | Replace duplicate implementation with re-export facade; owner: maintainer | Test facade imports and full suite. Residual: external callers may depend on undocumented internals. |
| F-03 | Stale run instructions → user invokes wrong command/path → verification is unreliable | `README.md` | 2 | 2 | 4 | Correct README commands/tree; owner: maintainer | Execute documented commands from project root. Residual: future changes can stale docs. |
| F-04 | No authentication/persistence → real booking data introduced without access controls → disclosure or unauthorized changes | Future data integration | 1 | 3 | 3 | Keep data fictional; require security design before real data; owner: product/security owner | Review before any integration. Residual: not applicable to current offline prototype. |
| F-05 | No CI/release automation → manual checks omitted → defective changes may be delivered | Project workflow | 2 | 2 | 4 | Add CI only if project is intended for team/release use; owner: maintainer | Confirm CI exists and runs on proposed release. Residual: no CI is currently configured. |

### Top two risks selected for action
1. **F-01 (score 9):** test discovery failure.
2. **F-02 (score 6):** duplicated business logic.

## 5. Focused pattern decision

The booking rule function is a small deterministic policy with no interchangeable rule families or external interface to adapt. The Strategy pattern would add indirection without a current requirement for selectable booking policies. The Adapter pattern is also unnecessary because there is no incompatible external API.

The concrete maintainability defect was duplicated code in `booking.py`. The file was converted into a compatibility re-export facade that delegates to the canonical modules. This keeps the existing public import entry point while removing the second implementation of the booking rules and room model. No broader pattern framework was introduced.

## 6. Agent readiness audit

| Area | Assessment |
|---|---|
| Project structure | Modular separation exists; duplicate facade implementation was corrected. |
| README accuracy | Updated to match files and executable test commands. |
| Reproducible setup | Python 3.8+ and standard library only; no install step required. |
| Dependency management | No external dependencies; lockfile is unnecessary for current code. |
| Tests | 19 unittest cases; test discovery issue corrected. |
| Lint/type/build | No lint or type-check configuration; syntax compilation is available. |
| Security | No credentials, network calls, or real user data in supplied source. |
| Agent instructions | Root `AGENTS.md` added with architecture, safe commands, conventions, and prohibited actions. |

**Readiness level: 2 — suitable for controlled local development and review, not a production release.** The project has basic automated tests but no CI, authentication, persistence, or production deployment controls.

## 7. Implemented mitigations and verification

### Mitigation 1 — repair test discovery
- Renamed `test.booking.py` to `test_booking.py`.
- Updated README test commands and project tree.
- Baseline: documented test command failed to import; discovery ran zero tests.
- Final: named test command and discovery both execute 19 tests successfully.

### Mitigation 2 — remove duplicated booking implementation
- Replaced the duplicate implementation in `booking.py` with imports/re-exports from `models.py`, `catalog.py`, `rules.py`, and `services.py`.
- This makes the file a compatibility facade and establishes one canonical implementation of each rule/model.
- Verification: import smoke test, syntax compilation, and complete test suite pass.

### Final verification commands and observed results

| Command | Final result |
|---|---|
| `python --version` | Python 3.13.5 |
| `python -m py_compile booking.py catalog.py models.py presentation.py rules.py services.py` | Exit code 0 |
| `python -m unittest -v test_booking` | 19 tests passed |
| `python -m unittest discover -s . -p 'test_*.py' -v` | 19 tests passed |
| `python -c "from booking import Room, get_room_catalog, can_book, filter_rooms, check_room_availability; print(len(get_room_catalog()), can_book(550, 600, 540, False, []))"` | `4 True` |

The execution environment emitted a spreadsheet-runtime warmup traceback during Python startup; it did not prevent compilation or test execution. The commands' exit codes and unittest results above are the observed results.

## 8. Background-agent safeguards

For any future asynchronous agent work:
- Use an isolated branch or worktree; do not work directly on the release branch.
- Allow edits only to named source, test, and documentation files.
- Permit only read, diff, syntax-check, and test commands; prohibit destructive shell commands, deployment, publishing, credential access, and dependency changes.
- Require a written plan before edits and a file-by-file diff afterward.
- Require actual test output, not a textual claim of success.
- Stop on unexpected files, secrets, network access, or failing tests.
- A human must inspect the diff, approve the changes, merge, and authorize any deployment.
- Keep the original archive/baseline snapshot for rollback; revert the isolated branch if verification fails.

## 9. Release decision

**Decision: CONDITIONAL GO for local educational/demo use; NO-GO for production use.**

The two highest-priority confirmed issues have been mitigated, and all 19 tests pass after the changes. The project remains a local prototype with in-memory fictional data, no authentication, no persistence, and no CI/release controls. Production use requires a separate design and security review, real-data access controls, persistence validation, and deployment-level testing.

## 10. AI reflection (200–300 words)

AI assistance was used to inspect the supplied project, compare the implementation with the assignment requirements, identify candidate risks, and help structure the audit. The assistant reviewed the Python modules, README, and unittest source, then ran the documented commands rather than treating the README's expected output as proof.

The most useful finding was the mismatch between the actual test filename, `test.booking.py`, and the documented module name, `test_booking.py`. Running the baseline commands confirmed that the named test command failed to import the module and unittest discovery ran zero tests. Renaming the test file made the existing 19 tests discoverable. A second useful finding was that `booking.py` duplicated the room model, catalog, filtering, availability, and booking rules already implemented in focused modules. It was changed into a compatibility facade that re-exports the canonical implementations.

AI suggestions were treated as candidates, not automatically accepted conclusions. In particular, a Strategy or Adapter pattern was not introduced because the current project has no interchangeable booking policies or incompatible external interface. The supplied archive also had no Git metadata, so a historical commit hash could not be claimed. Test results were verified by executing the commands in the working copy. The environment printed an unrelated spreadsheet-runtime warmup traceback, but the Python commands still returned the recorded exit codes and all 19 tests passed.

Adding `AGENTS.md` improved the process by documenting safe commands, project boundaries, test expectations, and prohibited actions for future agents. Next improvements should include CI if the project becomes collaborative, stronger input validation for malformed catalog data, and a security review before introducing real users or persistent booking records.
