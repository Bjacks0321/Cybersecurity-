
# Enhanced Algorithm — Testing and Validation Results

## 1. Overview

This document records the functional testing, security validation,
exception testing, and automated testing performed against the enhanced
IP allow list management algorithm developed in December 2026.

The enhanced implementation extends the original Python cybersecurity
coursework through additional validation, modular programming,
input file protection, execution reporting, and automated software
testing.

The original coursework and baseline implementation are preserved
separately from the enhanced implementation.

## 2. Testing Objectives

The testing process was designed to verify that the enhanced algorithm:

- Correctly validates IPv4 and IPv6 addresses.
- Reads IP address files using supported text encodings.
- Removes all occurrences of designated IP addresses.
- Preserves the order of retained addresses.
- Preserves duplicate addresses not designated for removal.
- Recognizes equivalent IPv6 address representations.
- Generates accurate execution statistics.
- Writes filtered results to a separate output file.
- Protects original input files against accidental overwriting.
- Detects hard links referencing original input files.
- Rejects invalid input and unsupported file encodings.
- Handles missing files and invalid output destinations.
- Preserves existing output files when input validation fails.
- Handles empty input files and complete address removal.

## 3. Testing Environment

| Component | Configuration |
| --- | --- |
| Operating System | Microsoft Windows |
| Programming Language | Python |
| Python Version | 3.11.9 |
| Development Environment | Visual Studio Code |
| Terminal | PowerShell |
| Testing Framework | Python unittest |
| Integrity Verification | SHA-256 |
| Test Data | Synthetic IPv4 and IPv6 addresses |
| Test Isolation | Python TemporaryDirectory |
| Final Verification Date | December 20, 2026 |

The enhanced algorithm and automated test suite use Python standard
library modules.

No production systems, live network configurations, or confidential
organizational data were used during testing.

## 4. Testing Methodology

Testing was performed through multiple stages:

1. Python syntax validation.
2. Runtime module import validation.
3. Manual function-level testing.
4. Manual integrated processing testing.
5. Input file protection testing.
6. Exception and error handling testing.
7. Edge case testing.
8. Automated unit and integration testing.
9. Final regression testing.
10. Sample file integrity verification.

Temporary directories were used to isolate generated test files
from the original sample dataset.

SHA-256 hashes were compared before and after testing to verify
sample file integrity.

## 5. Baseline Dataset

The baseline dataset consists of three synthetic data files.

| File | Purpose |
| --- | --- |
| [allow_list.txt](sample-data/allow_list.txt) | Original IP allow list |
| [remove_list.txt](sample-data/remove_list.txt) | Addresses designated for removal |
| [expected_allow_list.txt](sample-data/expected_allow_list.txt) | Expected filtered output |

The original algorithm's testing results are documented separately
in [BASELINE-TEST-RESULTS.md](BASELINE-TEST-RESULTS.md).

### 5.1. Expected Processing Results

| Metric | Expected Result |
| --- | ---: |
| Original allow list entries | 10 |
| Removal list entries | 4 |
| Unique removal addresses | 4 |
| Removed entries | 4 |
| Retained entries | 6 |
| Matched removal addresses | 3 |
| Unmatched removal addresses | 1 |

Three unique removal addresses matched entries in the original
allow list. One of those addresses appeared more than once,
resulting in four total entries being removed.

### 5.2. Expected Filtered Output

```text
192.0.2.10
192.0.2.30
198.51.100.25
203.0.113.10
203.0.113.30
203.0.113.40
```

### 5.3. Actual Processing Results

The enhanced algorithm successfully processed the baseline dataset.

| Verification | Result |
| --- | --- |
| Output file created | PASS |
| Output created in temporary directory | PASS |
| Output entries matched expected entries | PASS |
| All designated matching addresses removed | PASS |
| Retained entry count matched expectations | PASS |
| Execution statistics matched expectations | PASS |
| Original sample files remained unchanged | PASS |

The actual filtered entries and execution statistics matched
the expected baseline results.

## 6. Input File Protection Testing

The enhanced processing function includes safeguards intended
to prevent the output file from overwriting either input file.

Both resolved path comparisons and existing-file identity
comparisons were evaluated.

| Test Scenario | Expected Behavior | Result |
| --- | --- | --- |
| Output references original allow list | Raise ValueError | PASS |
| Output references original removal list | Raise ValueError | PASS |
| Output is a hard link to the allow list | Raise ValueError | PASS |
| Output is a hard link to the removal list | Raise ValueError | PASS |

Temporary copies of the input files were used during these tests.

SHA-256 verification confirmed that the tested input files
remained unchanged following the rejected operations.

## 7. Exception and Error Handling Testing

The following exception scenarios were manually evaluated.

| Test Scenario | Observed Exception | Result |
| --- | --- | --- |
| Missing allow list file | FileNotFoundError | PASS |
| Missing removal list file | FileNotFoundError | PASS |
| Invalid allow list IP address | ValueError | PASS |
| Invalid removal list IP address | ValueError | PASS |
| Invalid allow list encoding | UnicodeDecodeError | PASS |
| Invalid removal list encoding | UnicodeDecodeError | PASS |
| Missing output parent directory | FileNotFoundError | PASS |
| Directory supplied as output | PermissionError | PASS |

The observed exceptions were consistent with the expected
behavior in the Windows testing environment.

No new output file was created during the tested input
validation and file-reading failures.

The original sample files remained unchanged.

## 8. Existing Output File Preservation

An existing output file was created in a temporary directory
to evaluate whether unsuccessful input processing would
overwrite previously generated results.

| Failure Scenario | Existing Output Preserved |
| --- | --- |
| Invalid allow list address | PASS |
| Invalid removal list address | PASS |
| Missing allow list file | PASS |
| Invalid allow list encoding | PASS |

SHA-256 comparisons confirmed that the existing output file
remained unchanged during all four tested scenarios.

These results demonstrate that the tested input-reading and
validation failures occurred before the output-writing stage.

They do not establish protection against every possible
failure during an active file-writing operation.

## 9. Manual Edge Case Testing

Five additional integrated edge cases were evaluated.

| Test ID | Scenario | Result |
| --- | --- | --- |
| EDGE-001 | Empty removal list | PASS |
| EDGE-002 | Empty allow list | PASS |
| EDGE-003 | Complete allow list removal | PASS |
| EDGE-004 | Duplicate allow and removal entries | PASS |
| EDGE-005 | Equivalent IPv6 address representations | PASS |

Each edge case verified:

- Output file creation.
- Expected filtered entries.
- Expected execution statistics.
- Input file integrity.
- Empty output file size, where applicable.

### Manual Edge Case Results

| Metric | Result |
| --- | ---: |
| Tests executed | 5 |
| Tests passed | 5 |
| Tests failed | 0 |
| Pass rate | 100% |

## 10. Automated Test Suite

The automated test suite was implemented using Python's
built-in unittest framework.

Test implementation:

[test_enhanced_algorithm.py](tests/test_enhanced_algorithm.py)

The suite contains six test classes covering individual
functions and integrated processing behavior.

### 10.1. Automated Test Categories

| Test Class | Test Category | Tests |
| --- | --- | ---: |
| TestIPValidation | IP address validation | 12 |
| TestFileReading | File reading and encoding | 14 |
| TestIPFiltering | IP address filtering | 17 |
| TestFileWriting | Output file writing | 12 |
| TestExecutionSummary | Execution statistics | 14 |
| TestIntegratedProcessing | End-to-end processing | 20 |
| **Total** | | **89** |

### 10.2. IP Address Validation

The validation tests evaluate:

- Valid IPv4 addresses.
- Compressed and expanded IPv6 addresses.
- Invalid IPv4 and IPv6 addresses.
- Empty strings and non-IP text.
- IPv4 and IPv6 CIDR notation rejection.
- Surrounding whitespace rejection.
- IPv4 and IPv6 boundary addresses.

Result: 12 of 12 tests passed.

### 10.3. File Reading

The file-reading tests evaluate:

- Original sample file contents.
- Address order preservation.
- Empty and whitespace-only files.
- Mixed whitespace separators.
- UTF-8 and UTF-8 BOM encoding.
- Duplicate address preservation.
- String path compatibility.
- Missing files and invalid encodings.
- Directories supplied as input.
- Original sample file integrity.

Result: 14 of 14 tests passed.

### 10.4. IP Address Filtering

The filtering tests evaluate:

- Expected baseline filtering results.
- Single and multiple address removal.
- Complete duplicate address removal.
- Duplicate removal list entries.
- Unmatched removal addresses.
- Retained address order.
- Empty input lists.
- Complete allow list removal.
- Equivalent IPv6 representations.
- Mixed IPv4 and IPv6 addresses.
- Invalid input address rejection.
- Original input list preservation.
- Retained duplicate address preservation.

Result: 17 of 17 tests passed.

### 10.5. File Writing

The file-writing tests evaluate:

- New output file creation.
- Expected output contents.
- Address order preservation.
- UTF-8 output without a BOM.
- Empty output file creation.
- Existing output replacement.
- Mixed IPv4 and IPv6 output.
- String path compatibility.
- Missing output parent directories.
- Function return behavior.
- Original input list preservation.
- Original sample file integrity.

Result: 12 of 12 tests passed.

### 10.6. Execution Summary

The execution summary tests evaluate:

- Baseline execution statistics.
- Total and unique removal address counts.
- Empty input lists.
- Complete address removal.
- Equivalent IPv6 address counting.
- Unmatched removal addresses.
- Invalid address rejection.
- Original input list preservation.
- Original sample file integrity.
- Expected summary keys and integer values.

Result: 14 of 14 tests passed.

### 10.7. Integrated Processing

The integrated processing tests evaluate:

- Complete baseline dataset processing.
- Original sample file integrity.
- Allow list and removal list overwrite protection.
- Hard-link protection for both input files.
- Missing input files.
- Invalid input addresses.
- Invalid input encodings.
- Missing output parent directories.
- Directories supplied as output.
- Existing output preservation on tested input errors.
- Empty allow and removal lists.
- Complete address removal.
- Duplicate address removal.
- Equivalent IPv6 address processing.

Result: 20 of 20 tests passed.

## 11. Final Automated Testing Results

The complete automated test suite was executed on
December 20, 2026, using Python 3.11.9.

| Test Category | Executed | Passed | Failed | Pass Rate |
| --- | ---: | ---: | ---: | ---: |
| IP address validation | 12 | 12 | 0 | 100% |
| File reading | 14 | 14 | 0 | 100% |
| IP address filtering | 17 | 17 | 0 | 100% |
| File writing | 12 | 12 | 0 | 100% |
| Execution summary | 14 | 14 | 0 | 100% |
| Integrated processing | 20 | 20 | 0 | 100% |
| **Total** | **89** | **89** | **0** | **100%** |

### 11.1. Final Execution Summary

| Metric | Verified Result |
| --- | --- |
| Total tests executed | 89 |
| Successful tests | 89 |
| Failures | 0 |
| Errors | 0 |
| Skipped tests | 0 |
| Pass rate | 100% |
| Observed execution time | 0.307 seconds |
| Final unittest status | OK |

### 11.2. Recorded Terminal Output

```text
----------------------------------------------------------------------
Ran 89 tests in 0.307s

OK
```

Execution time represents the observed local test run and
may vary across systems and subsequent executions.

## 12. Reproducing the Automated Tests

From the root of the cybersecurity portfolio repository,
execute the following command:

```powershell
python -B -m unittest discover -s ".\07-Python-Security-Automation\Independent-Implementation\tests" -p "test_enhanced_algorithm.py" -v
```

The verbose option displays individual test names and results.

The `-B` option prevents Python from writing bytecode cache files.

To display only the cumulative test results, omit the `-v` option:

```powershell
python -B -m unittest discover -s ".\07-Python-Security-Automation\Independent-Implementation\tests" -p "test_enhanced_algorithm.py"
```

Expected result:

```text
Ran 89 tests in ...s

OK
```

## 13. Data Integrity Verification

SHA-256 hashing was used to verify that the original sample
dataset remained unchanged during manual testing.

The following files were included in the manual sample
integrity comparisons:

- allow_list.txt
- remove_list.txt
- expected_allow_list.txt

The original sample file hashes matched before and after
manual testing and temporary directory cleanup.

The automated test suite also included sample file integrity
checks.

Following the final automated test execution, the original
allow list was verified against its previously established
SHA-256 baseline.

Result: PASS.

## 14. Security and Software Quality Practices

The enhanced implementation and testing process demonstrate:

| Practice | Application |
| --- | --- |
| Input validation | Reject invalid IP addresses before output generation |
| Data integrity | Verify sample files using SHA-256 |
| File protection | Reject output paths referencing input files |
| Defensive programming | Evaluate invalid input and exception scenarios |
| Modular programming | Test individual functions separately |
| Regression testing | Re-execute cumulative automated tests |
| Test isolation | Generate test files in temporary directories |
| Reproducibility | Provide executable automated test commands |
| Traceability | Preserve baseline and enhanced testing documentation |
| Data privacy | Use synthetic IP address data |

## 15. Testing Limitations

The following limitations apply to the verified results:

- Testing was performed locally on Windows using Python 3.11.9.
- Testing used synthetic data rather than production network data.
- Cross-platform compatibility was not independently verified.
- Large-scale performance and stress testing were not performed.
- Formal code coverage measurements were not collected.
- Concurrent file modification scenarios were not evaluated.
- Atomic output writing and recovery from interrupted writes
  were not established.
- The algorithm does not directly modify firewall rules or
  enforce network access control policies.

A 100% automated test pass rate indicates that all implemented
test cases passed. It does not establish complete code coverage,
the absence of all defects, or production readiness.

## 16. Conclusion

The enhanced IP allow list management algorithm successfully
passed the documented manual verification scenarios and all
89 automated tests.

The verified results demonstrate correct baseline processing,
IPv4 and IPv6 validation, address filtering, execution reporting,
input file protection, exception handling, and integrated
processing within the tested environment.

The original sample dataset was preserved throughout the
verified testing activities.

The enhanced implementation demonstrates the practical
application of Python programming, cybersecurity automation,
defensive programming, software testing, and data integrity
verification.

## 17. Related Project Files

- [Original algorithm](src/original_algorithm.py)
- [Enhanced algorithm](src/enhanced_algorithm.py)
- [Automated test suite](tests/test_enhanced_algorithm.py)
- [Baseline testing results](BASELINE-TEST-RESULTS.md)
- [Original sample allow list](sample-data/allow_list.txt)
- [Sample removal list](sample-data/remove_list.txt)
- [Expected filtered output](sample-data/expected_allow_list.txt)
- [Project README](../README.md)

---

**Testing Status:** Complete

**Final Automated Test Result:** 89/89 Passed

**Final Verification Date:** December 20, 2026
