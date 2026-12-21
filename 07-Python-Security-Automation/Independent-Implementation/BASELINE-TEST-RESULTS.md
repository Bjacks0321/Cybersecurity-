
# Baseline Test Results

## Project 07 — Python Security Automation

## 1. Overview

This document records the baseline testing results for the original
Python file update algorithm reproduced from coursework completed
in 2025 as part of the Google Cybersecurity Professional Certificate.

Baseline testing was conducted on December 19, 2026, as part of
a subsequent portfolio development and testing exercise.

The purpose of baseline testing was to evaluate the original
algorithm's behavior, identify functional limitations, and establish
a reference for developing and testing an enhanced implementation.

All testing was performed using synthetic IP address data.
No actual organizational, employee, patient, or production
network information was used.

## 2. Testing Environment

| Component | Description |
| --- | --- |
| Operating System | Windows |
| Development Environment | Visual Studio Code |
| Python Version | Python 3.11.9 |
| Terminal | PowerShell |
| Version Control | Git and GitHub |
| Integrity Verification | SHA-256 |
| Testing Method | Manual functional and integrity testing |
| Test Date | December 19, 2026 |

## 3. Test Objectives

- Verify the syntax of the reproduced Python algorithm.
- Execute the original algorithm using synthetic test data.
- Compare actual results against expected results.
- Identify functional limitations involving duplicate IP addresses.
- Verify the integrity of the original sample data.
- Document findings before developing an enhanced implementation.

## 4. Test Files

| File | Purpose |
| --- | --- |
| [original_algorithm.py](src/original_algorithm.py) | Reproduction of the original coursework algorithm |
| [allow_list.txt](sample-data/allow_list.txt) | Original synthetic allow list |
| [remove_list.txt](sample-data/remove_list.txt) | IP addresses designated for removal |
| [expected_allow_list.txt](sample-data/expected_allow_list.txt) | Expected output after complete removal |

The sample IP addresses were selected from documentation-only
IPv4 address ranges defined in RFC 5737.

## 5. Test Methodology

Baseline testing was conducted using the following procedure:

1. Validate the Python source code syntax.
2. Create a temporary testing directory outside the repository.
3. Copy the original sample allow list into the temporary directory.
4. Verify that the original file and temporary copy have matching
   SHA-256 hashes before execution.
5. Load the removal list from the synthetic sample data.
6. Execute the original algorithm against the temporary copy.
7. Examine the resulting IP address entries.
8. Compare actual results against expected results.
9. Identify and document functional discrepancies.
10. Verify the integrity of the original sample dataset.

Using a temporary copy prevented the baseline algorithm from
directly overwriting the repository's original sample allow list.

## 6. Baseline Test Data

### Original Allow List

```text
192.0.2.10
192.0.2.20
192.0.2.30
192.0.2.20
198.51.100.15
198.51.100.25
203.0.113.10
203.0.113.20
203.0.113.30
203.0.113.40
```

### Removal List

```text
192.0.2.20
198.51.100.15
203.0.113.20
203.0.113.99
```

The removal list includes an IP address that does not exist
in the original allow list.

The original allow list intentionally contains two occurrences
of 192.0.2.20 to evaluate duplicate removal behavior.

### Expected Output

```text
192.0.2.10
192.0.2.30
198.51.100.25
203.0.113.10
203.0.113.30
203.0.113.40
```

### Actual Baseline Output

```text
192.0.2.10
192.0.2.30
192.0.2.20
198.51.100.25
203.0.113.10
203.0.113.30
203.0.113.40
```

## 7. Baseline Test Results

| Test ID | Test Description | Expected Result | Actual Result | Status |
| --- | --- | --- | --- | --- |
| BT-001 | Python syntax validation | Valid syntax | Valid syntax | PASS |
| BT-002 | Temporary copy integrity | Matching SHA-256 hashes | Matching hashes | PASS |
| BT-003 | Algorithm execution | Successful execution | Successful execution | PASS |
| BT-004 | Removal of all designated IP entries | Four entries removed | Three entries removed | FAIL |
| BT-005 | Duplicate IP address removal | Zero remaining occurrences | One remaining occurrence | FAIL |
| BT-006 | Nonexistent IP address handling | No execution error | No execution error | PASS |
| BT-007 | Expected output entry count | Six entries | Seven entries | FAIL |
| BT-008 | Complete output comparison | Exact logical match | Output mismatch | FAIL |

### Results Summary

| Metric | Result |
| --- | --- |
| Original allow list entries | 10 |
| Removal list entries | 4 |
| Expected entries removed | 4 |
| Actual entries removed | 3 |
| Expected remaining entries | 6 |
| Actual remaining entries | 7 |
| Unexpected remaining IP address | 192.0.2.20 |
| Removal effectiveness for this dataset | 75% |
| Overall functional result | FAIL |

The removal effectiveness percentage applies only to this
specific synthetic test dataset.

## 8. Defect Report

### DEF-001 — Incomplete Duplicate IP Address Removal

| Category | Description |
| --- | --- |
| Defect ID | DEF-001 |
| Affected Module | original_algorithm.py |
| Affected Function | update_allow_list() |
| Defect Type | Functional logic defect |
| Root Cause | List removal operates on the first matching occurrence per call |
| Expected Behavior | Remove every occurrence of a designated IP address |
| Actual Behavior | One duplicate occurrence remains |
| Reproducibility | Confirmed |
| Resolution Status | Pending enhanced implementation |

### Affected Code

```python
for element in remove_list:
    if element in ip_addresses:
        ip_addresses.remove(element)
```

### Root Cause Analysis

The Python list remove() method removes only the first
matching occurrence of a specified value.

Because 192.0.2.20 appears twice in the original allow list
but only once in the removal list, the original algorithm
removes one occurrence and leaves the other occurrence intact.

### Potential Security Impact

If this algorithm were used to maintain an allow list that
supports an actual access control mechanism, incomplete
removal could leave an address authorized after it was
designated for removal.

This project demonstrates text file manipulation rather than
direct enforcement of network access controls.

### Proposed Resolution

Develop an enhanced implementation that removes every
occurrence of an IP address designated for removal while
preserving the order of the remaining entries.

The original algorithm will remain unchanged as a baseline
reference for comparison.

## 9. File Integrity Investigation

### Investigation Overview

During subsequent sample data verification, a SHA-256
hash mismatch was detected in the original sample allow list.

The file size decreased from 136 bytes to 132 bytes.

Manual formatting corrections had been made to the sample
text files, including removing extra blank lines and moving
the IP address entries to begin on the first line.

### Investigation Findings

| Verification | Result |
| --- | --- |
| Original file size | 136 bytes |
| Verified file size | 132 bytes |
| File size difference | 4 bytes |
| Current carriage return count | 9 |
| Current line feed count | 9 |
| Current line ending format | CRLF |
| Current trailing newline | Not present |
| Original IP address entries | 10 |
| Verified IP address entries | 10 |
| Duplicate IP occurrences | 2 |
| IP address sequence comparison | Identical |
| Logical data integrity | Preserved |
| Original byte-level integrity | Changed |

### Historical SHA-256 Hash

```text
A3C9787887E3921349E9D5F1626C529A24BFC00F356A8EEAA77AF6FC29775DE4
```

### Verified SHA-256 Baseline

```text
0FFA1AE2D6F823A2D4F8DBCAA2CB85F6109A909D08BB6D34001EE0940E195739
```

### Root Cause Assessment

The likely cause of the hash mismatch was the removal of
extra newline characters during manual file formatting
corrections.

The four-byte difference is consistent with the removal
of two Windows CRLF sequences.

However, the exact original formatting bytes could not
be independently confirmed because an unchanged copy of
the original byte sequence was no longer available.

### Investigation Resolution

Hexadecimal inspection, entry count verification, duplicate
entry verification, and exact logical sequence comparison
confirmed that the intended IP address dataset remained intact.

A new SHA-256 integrity baseline was established using the
verified sample allow list.

The historical hash was retained for documentation purposes.

The new baseline applies to the verified local file bytes.
Future formatting or line ending conversions may produce
a different hash without changing the logical dataset.

## 10. Technical Skills Demonstrated

### Python Programming

- File input and output.
- String manipulation.
- List manipulation.
- Conditional statements.
- Loop execution.
- Algorithm behavior analysis.

### Software Testing and Quality Assurance

- Test data preparation.
- Expected and actual result comparison.
- Functional testing.
- Edge case identification.
- Defect reproduction.
- Root cause analysis.
- Technical defect documentation.

### Cybersecurity

- File integrity verification.
- SHA-256 hashing.
- Hexadecimal file inspection.
- Logical data integrity verification.
- Access control data maintenance concepts.
- Security-related defect analysis.

### Development Tools

- Visual Studio Code.
- Python.
- PowerShell.
- Git.
- GitHub.

## 11. Testing Limitations

- Testing was conducted using synthetic IPv4 address data.
- Baseline testing was performed manually.
- The original coursework environment was not reproduced.
- The original formatting bytes associated with the historical
  SHA-256 hash could not be independently recovered.
- The algorithm does not directly enforce network access controls.
- Production deployment and integration were outside the scope
  of this testing activity.
- Automated unit testing and enhanced implementation testing
  have not yet been completed.

## 12. Conclusion

Baseline testing successfully reproduced the original algorithm
and identified a functional limitation involving duplicate
IP address removal.

The testing activity confirmed that the original algorithm
does not remove every occurrence of an IP address when
duplicate entries exist in the allow list.

The file integrity investigation also confirmed that the
intended synthetic dataset remained logically intact despite
a change in its underlying file bytes.

These findings establish a documented reference for developing
an enhanced Python implementation and evaluating its behavior
through subsequent functional and automated testing.

---

[Return to Project 07 — Python Security Automation](../README.md)
