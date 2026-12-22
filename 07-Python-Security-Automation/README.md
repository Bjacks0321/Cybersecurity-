
# Project 07 — Python Security Automation

## 1. Project Overview

This project demonstrates the use of Python to automate IP allow list management, validate network addresses, protect source files, and verify security-related file processing through structured software testing.

The project originated as a guided assignment completed during the Google Cybersecurity Professional Certificate program. In December 2026, the original assignment was extended through an independent implementation that introduced enhanced functionality, defensive programming practices, file integrity verification, exception handling, and automated testing.

The enhanced implementation removes designated IP addresses from an allow list while preserving the original input files and generating a separate filtered output file.

All implementation and testing activities use synthetic IP address data in a controlled local development environment.

## 2. Project Details

| Category | Description |
| --- | --- |
| Project Type | Guided cybersecurity coursework and subsequent independent implementation |
| Focus Area | Python security automation |
| Programming Language | Python |
| Python Version | 3.11.9 |
| Development Environment | Visual Studio Code |
| Operating System | Windows |
| Command-Line Environment | PowerShell |
| Testing Framework | Python unittest |
| Address Support | IPv4 and IPv6 |
| Integrity Verification | SHA-256 |
| Version Control | Git and GitHub |
| Automated Test Results | 89 of 89 passed |
| Implementation Status | Complete |
| Testing Status | Complete |

## 3. Original Coursework

### Assignment Scenario

The original Google Cybersecurity assignment presented a simulated healthcare organization that maintained an IP allow list for a restricted subnetwork.

The objective was to develop a Python algorithm that removed designated IP addresses from the allow list when those addresses were no longer authorized.

The assignment introduced foundational Python programming concepts used in cybersecurity automation, including:

- Opening and reading files.
- Using context managers.
- Converting strings into lists.
- Iterating through list elements.
- Evaluating conditional statements.
- Removing designated IP addresses.
- Converting lists into strings.
- Writing updated information to files.

The healthcare organization described in the assignment was a simulated coursework scenario. No actual healthcare systems, patient information, employer data, or production network resources were used.

### Original Coursework Resources

- [Algorithm for file updates in Python](Assignments/Algorithm%20for%20file%20updates%20in%20Python.pdf)
- [Original assignment README](Assignments/README.md)
- [Instructions for including Python code](Supporting%20Documents/Instructions%20for%20including%20Python%20code.pdf)

The original coursework materials are retained separately from the subsequent implementation.

## 4. Independent Implementation

In December 2026, the original coursework was extended into a locally executable Python project.

The purpose of this implementation was to move beyond the original written assignment and evaluate the algorithm through practical programming, controlled execution, functional testing, and technical documentation.

The implementation consists of two algorithm versions:

| Version | Purpose |
| --- | --- |
| Original algorithm | Establish baseline behavior based on the original coursework |
| Enhanced algorithm | Introduce validation, improved filtering, file protection, execution summaries, and exception handling |

The independent implementation also includes synthetic sample data, documented testing results, and a reusable automated test suite.

### Development Objectives

- Reproduce the original algorithm in a local Python environment.
- Establish expected behavior using a controlled baseline dataset.
- Identify limitations in the original approach.
- Develop an enhanced implementation.
- Validate IPv4 and IPv6 addresses.
- Improve duplicate address handling.
- Preserve original input files.
- Generate a separate filtered output file.
- Produce structured execution summaries.
- Evaluate normal, exceptional, and edge-case behavior.
- Implement repeatable automated tests.
- Document verified results and technical limitations.

## 5. Original Algorithm Assessment

The original algorithm demonstrates a foundational approach to updating an IP allow list using Python file operations, list manipulation, conditional logic, and iteration.

The original implementation was evaluated using synthetic sample data to establish baseline behavior before developing the enhanced version.

### Identified Improvement Areas

The enhanced implementation addresses several areas beyond the original coursework:

- Explicit IP address validation.
- Complete removal of duplicate matching entries.
- Recognition of equivalent IPv6 representations.
- Separation of input and output files.
- Protection against accidental input file overwrites.
- Structured execution summaries.
- Explicit exception behavior.
- Repeatable automated testing.

### Baseline Implementation Resources

- [Original algorithm source code](Independent-Implementation/src/original_algorithm.py)
- [Baseline testing results](Independent-Implementation/BASELINE-TEST-RESULTS.md)

## 6. Enhanced Algorithm

The enhanced algorithm provides a modular implementation of IP allow list processing.

The implementation separates individual responsibilities into dedicated Python functions.

| Function | Responsibility |
| --- | --- |
| `is_valid_ip()` | Validate individual IPv4 and IPv6 addresses |
| `read_ip_file()` | Read IP address entries from a text file |
| `filter_ip_addresses()` | Remove designated addresses while preserving retained entry order |
| `write_ip_file()` | Write filtered IP address entries to an output file |
| `generate_execution_summary()` | Calculate structured processing statistics |
| `process_allow_list()` | Coordinate integrated allow list processing |

### Technical Enhancements

| Enhancement | Description |
| --- | --- |
| IPv4 validation | Reject malformed IPv4 addresses |
| IPv6 validation | Support valid compressed and expanded IPv6 addresses |
| Address equivalence | Recognize equivalent IPv6 representations during matching |
| Duplicate removal | Remove every occurrence of an address designated for removal |
| Order preservation | Preserve the original order of retained addresses |
| Retained duplicates | Preserve duplicate entries that are not designated for removal |
| Separate output | Generate filtered results without intentionally modifying source files |
| Input overwrite protection | Reject output paths that refer to input files |
| Hard-link protection | Reject tested hard-link aliases of input files |
| Encoding support | Read UTF-8 and UTF-8 files containing a byte order mark |
| Execution reporting | Return structured processing statistics |
| Exception handling | Reject invalid inputs and propagate relevant file operation errors |

[View the enhanced algorithm source code](Independent-Implementation/src/enhanced_algorithm.py)

## 7. Algorithm Workflow

The enhanced implementation follows a structured processing workflow.

```mermaid
flowchart TD
    A[Start] --> B[Supply allow list, removal list, and output paths]
    B --> C[Resolve paths and check input file overwrite protection]
    C --> D[Read input files]
    D --> E[Validate IP addresses]
    E --> F[Filter designated IP addresses]
    F --> G[Calculate execution summary]
    G --> H[Write filtered output]
    H --> I[Return execution summary]
    I --> J[End]
    C -. Path or protection error .-> K[Raise exception]
    D -. Input error .-> K
    E -. Validation error .-> K
    H -. File operation error .-> K
```


The workflow illustrates the main processing responsibilities at a conceptual level.

Input validation and filtering are performed before the filtered output is written.

When an input validation error occurs, processing stops rather than generating an output based on invalid input data.

## 8. Security Controls and Defensive Programming

### Input Validation

The enhanced implementation validates IP addresses before processing them.

Supported input includes valid individual IPv4 and IPv6 addresses.

Malformed addresses, non-IP text, and CIDR network notation are rejected as individual address entries.

This reduces the risk of processing malformed address data.

### Source File Protection

The implementation uses separate input and output paths.

Protection mechanisms were evaluated against:

- Direct overwrite attempts targeting the allow list.
- Direct overwrite attempts targeting the removal list.
- Hard-link aliases of the allow list.
- Hard-link aliases of the removal list.

The tested overwrite attempts were rejected successfully.

### File Integrity Verification

SHA-256 hashes were used during testing to compare file contents before and after execution.

Integrity checks verified that the original sample files remained unchanged during the tested operations.

Hash comparison was also used to verify that an existing output file remained unchanged when selected input errors occurred.

SHA-256 verification is a testing mechanism used to demonstrate file preservation. It is not presented as a continuous integrity monitoring service.

### Exception Handling

The implementation was evaluated against invalid and exceptional conditions, including:

- Missing input files.
- Invalid IP addresses.
- Invalid UTF-8 encoding.
- Missing output parent directories.
- Directories supplied as file destinations.
- Attempts to overwrite protected input files.

Expected exceptions were verified through manual testing and automated test assertions.

### Controlled Test Environment

Testing used synthetic data and temporary directories to isolate generated files from the original sample dataset.

Temporary test artifacts were cleaned up after manual testing.

No production systems or live access control configurations were modified.

## 9. Sample Dataset and Processing Results

The independent implementation includes three synthetic data files.

| File | Purpose |
| --- | --- |
| [allow_list.txt](Independent-Implementation/sample-data/allow_list.txt) | Original IP allow list |
| [remove_list.txt](Independent-Implementation/sample-data/remove_list.txt) | IP addresses designated for removal |
| [expected_allow_list.txt](Independent-Implementation/sample-data/expected_allow_list.txt) | Expected filtered output |

The expected output file provides a reference for evaluating the algorithm's filtering behavior.

### Execution Summary

The enhanced implementation returns a structured dictionary containing the following fields:

| Summary Field | Description |
| --- | --- |
| `original_entries` | Total entries in the original allow list |
| `removal_list_entries` | Total entries in the removal list |
| `unique_removal_addresses` | Number of distinct removal addresses |
| `removed_entries` | Total allow list entries removed |
| `retained_entries` | Total allow list entries retained |
| `matched_removal_addresses` | Distinct removal addresses found in the allow list |
| `unmatched_removal_addresses` | Distinct removal addresses not found in the allow list |

The distinction between removed entries and matched removal addresses allows the summary to account for duplicate entries.

Detailed baseline and enhanced processing results are available in the testing documentation.

## 10. Testing and Validation

The enhanced implementation was evaluated through manual functional testing, integrated processing tests, exception testing, edge-case testing, and automated regression testing.

### Manual Testing

Manual testing evaluated:

- Individual function behavior.
- Valid and invalid IP addresses.
- File reading and writing.
- Address filtering.
- Duplicate address removal.
- Equivalent IPv6 address matching.
- Execution summary accuracy.
- Integrated allow list processing.
- Input file overwrite protection.
- File integrity preservation.
- Exception behavior.
- Edge-case processing.

Five dedicated integrated edge-case scenarios were executed successfully.

### Automated Testing

A reusable automated test suite was implemented using Python's built-in `unittest` framework.

The suite contains six test classes covering individual functions and integrated processing behavior.

| Test Category | Test Cases | Passed | Failed |
| --- | ---: | ---: | ---: |
| IP address validation | 12 | 12 | 0 |
| File reading | 14 | 14 | 0 |
| IP address filtering | 17 | 17 | 0 |
| File writing | 12 | 12 | 0 |
| Execution summaries | 14 | 14 | 0 |
| Integrated processing | 20 | 20 | 0 |
| **Total** | **89** | **89** | **0** |

### Final Automated Test Results

| Metric | Result |
| --- | --- |
| Total automated tests | 89 |
| Passed | 89 |
| Failed | 0 |
| Errors | 0 |
| Skipped | 0 |
| Test pass rate | 100% |
| Final verification date | December 20, 2026 |
| Python version | 3.11.9 |

Final verification output:

```text
Ran 89 tests in 0.307s

OK
```

Execution time reflects the recorded local verification run and may vary across environments.

The 100% pass rate applies to the implemented test cases and does not represent a measurement of source code coverage.

### Testing Documentation

- [Baseline testing results](Independent-Implementation/BASELINE-TEST-RESULTS.md)
- [Enhanced testing results](Independent-Implementation/ENHANCED-TEST-RESULTS.md)
- [Automated test suite](Independent-Implementation/tests/test_enhanced_algorithm.py)

## 11. Running the Enhanced Implementation

### Prerequisites

- Python 3.11 or a compatible Python environment.
- A local copy of the repository.
- Access to a command-line environment.

The enhanced implementation and automated test suite use Python standard library functionality.

### Clone the Repository

```powershell
git clone https://github.com/Bjacks0321/Cybersecurity-.git
cd Cybersecurity-
```

### Navigate to the Independent Implementation

```powershell
cd ".\07-Python-Security-Automation\Independent-Implementation"
```

### Start Python

```powershell
python -B
```

### Import the Enhanced Algorithm

Execute the following commands inside the Python interactive interpreter:

```python
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path("src").resolve()))

from enhanced_algorithm import process_allow_list
```

### Process the Sample Dataset

```python
sample_path = Path("sample-data")

with TemporaryDirectory() as temp_dir:
    output_file = Path(temp_dir) / "updated_allow_list.txt"
    summary = process_allow_list(
        sample_path / "allow_list.txt",
        sample_path / "remove_list.txt",
        output_file
    )
    print(summary)
    print(output_file.read_text(encoding="utf-8"))

```

The example generates the filtered output inside a temporary directory.

The original sample files remain separate from the generated output. The temporary output is automatically removed when the context manager exits.

Exit the Python interpreter:

```python
exit()
```

## 12. Running the Automated Tests

From the `Independent-Implementation` directory, execute:

```powershell
python -B -m unittest discover -s ".\tests" -p "test_enhanced_algorithm.py" -v
```

Alternatively, from the repository root, execute:

```powershell
python -B -m unittest discover -s ".\07-Python-Security-Automation\Independent-Implementation\tests" -p "test_enhanced_algorithm.py" -v
```

The `-v` option displays individual test names and results.

The `-B` option prevents Python from generating bytecode cache files during execution.

The automated test suite provides repeatable verification of the enhanced implementation without requiring live network access or production data.

## 13. Repository Structure

```text
07-Python-Security-Automation/
|
|-- README.md
|
|-- Assignments/
|   |-- Algorithm for file updates in Python.pdf
|   |-- README.md
|
|-- Independent-Implementation/
|   |-- BASELINE-TEST-RESULTS.md
|   |-- ENHANCED-TEST-RESULTS.md
|   |
|   |-- sample-data/
|   |   |-- allow_list.txt
|   |   |-- expected_allow_list.txt
|   |   |-- remove_list.txt
|   |
|   |-- src/
|   |   |-- enhanced_algorithm.py
|   |   |-- original_algorithm.py
|   |
|   |-- tests/
|       |-- test_enhanced_algorithm.py
|
|-- Supporting Documents/
    |-- Instructions for including Python code.pdf
```

This structure separates original coursework, executable source code, synthetic sample data, automated tests, and technical documentation.

## 14. Technical Skills Demonstrated

| Skill Area | Applied Concepts |
| --- | --- |
| Python programming | Functions, conditional logic, iteration, lists, sets, and dictionaries |
| Security automation | Automated IP allow list processing |
| Network security fundamentals | IPv4, IPv6, and IP-based access control concepts |
| Defensive programming | Input validation and source file protection |
| File processing | Reading, writing, encoding, and path management |
| Data integrity | SHA-256 hash comparison |
| Software testing | Unit testing, integration testing, and regression testing |
| Quality assurance | Expected-result comparison and test assertions |
| Exception handling | Invalid input and filesystem error evaluation |
| Test isolation | Temporary directories and synthetic datasets |
| Technical documentation | Implementation instructions, test results, and limitations |
| Development tools | Python, Visual Studio Code, PowerShell, Git, and GitHub |

## 15. Technical Limitations

The implementation is a controlled educational and portfolio project rather than a production-ready access control management platform.

Its verified scope is limited to local file-based IP allow list processing.

The implementation:

- Does not directly modify firewall rules.
- Does not enforce live network access control policies.
- Does not authenticate users or devices.
- Does not process CIDR network ranges as individual addresses.
- Does not integrate with production security platforms.
- Does not provide continuous file integrity monitoring.
- Does not establish protection against every possible filesystem race condition or interrupted write.
- Does not establish production-scale performance or scalability.
- Has not been comprehensively validated across all operating systems.

Successful automated testing demonstrates that the implementation satisfies the behavior evaluated by the documented test cases.

It does not establish that the implementation is free of all possible defects or suitable for unrestricted production deployment.

## 16. Project Resources

### Original Coursework

- [Original assignment PDF](Assignments/Algorithm%20for%20file%20updates%20in%20Python.pdf)
- [Original assignment README](Assignments/README.md)
- [Supporting assignment instructions](Supporting%20Documents/Instructions%20for%20including%20Python%20code.pdf)

### Source Code

- [Original algorithm](Independent-Implementation/src/original_algorithm.py)
- [Enhanced algorithm](Independent-Implementation/src/enhanced_algorithm.py)

### Sample Data

- [Original allow list](Independent-Implementation/sample-data/allow_list.txt)
- [Removal list](Independent-Implementation/sample-data/remove_list.txt)
- [Expected filtered output](Independent-Implementation/sample-data/expected_allow_list.txt)

### Testing and Validation

- [Baseline testing documentation](Independent-Implementation/BASELINE-TEST-RESULTS.md)
- [Enhanced testing documentation](Independent-Implementation/ENHANCED-TEST-RESULTS.md)
- [Automated test suite](Independent-Implementation/tests/test_enhanced_algorithm.py)

---

**Original Coursework:** Google Cybersecurity Professional Certificate

**Subsequent Implementation:** December 2026

**Implementation Status:** Complete

**Testing Status:** Complete

**Final Automated Test Result:** 89/89 Passed

**Final Verification Date:** December 20, 2026

[Return to the Cybersecurity Portfolio](../README.md)
