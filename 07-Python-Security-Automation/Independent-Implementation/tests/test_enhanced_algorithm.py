"""
Automated Test Suite for Enhanced IP Allow List Management

Project 07 - Python Security Automation

This module provides automated testing for the enhanced
IP allow list management algorithm developed in December 2026.

Testing coverage includes:
- IPv4 and IPv6 address validation.
- Input file reading and encoding handling.
- Complete removal of designated IP addresses.
- Duplicate address handling and order preservation.
- Output file creation and writing.
- Execution summary accuracy.
- Integrated allow list processing.
- Input file integrity and overwrite protection.
- Exception handling and edge cases.

All testing uses synthetic IP address data.
Temporary directories isolate generated test files from
the original sample dataset.

Testing framework: Python unittest
"""

import sys
import unittest

from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from shutil import copy2
from os import link


# Resolve the independent implementation directory.
PROJECT_PATH = Path(__file__).resolve().parents[1]

# Identify the source code and sample data directories.
SOURCE_PATH = PROJECT_PATH / "src"
SAMPLE_PATH = PROJECT_PATH / "sample-data"

# Make the enhanced algorithm module available for testing.
sys.path.insert(0, str(SOURCE_PATH))

# Import the functions under test.
from enhanced_algorithm import (
    is_valid_ip,
    read_ip_file,
    filter_ip_addresses,
    write_ip_file,
    generate_execution_summary,
    process_allow_list,
)


class TestIPValidation(unittest.TestCase):
    """Test IPv4 and IPv6 address validation."""

    def test_valid_ipv4(self):
        """VAL-001: Accept a valid IPv4 address."""
        self.assertTrue(is_valid_ip("192.0.2.10"))

    def test_valid_compressed_ipv6(self):
        """VAL-002: Accept a compressed IPv6 address."""
        self.assertTrue(is_valid_ip("2001:db8::1"))

    def test_valid_expanded_ipv6(self):
        """VAL-003: Accept an expanded IPv6 address."""
        self.assertTrue(
            is_valid_ip("2001:0db8:0000:0000:0000:0000:0000:0001")
        )

    def test_invalid_ipv4(self):
        """VAL-004: Reject an invalid IPv4 address."""
        self.assertFalse(is_valid_ip("999.0.2.10"))

    def test_invalid_ipv6(self):
        """VAL-005: Reject an invalid IPv6 address."""
        self.assertFalse(is_valid_ip("2001:db8::gg"))

    def test_empty_string(self):
        """VAL-006: Reject an empty string."""
        self.assertFalse(is_valid_ip(""))

    def test_non_ip_text(self):
        """VAL-007: Reject non-IP text."""
        self.assertFalse(is_valid_ip("invalid-ip"))

    def test_ipv4_cidr_notation(self):
        """VAL-008: Reject IPv4 network notation."""
        self.assertFalse(is_valid_ip("192.0.2.0/24"))

    def test_ipv6_cidr_notation(self):
        """VAL-009: Reject IPv6 network notation."""
        self.assertFalse(is_valid_ip("2001:db8::/32"))

    def test_surrounding_whitespace(self):
        """VAL-010: Reject surrounding whitespace."""
        self.assertFalse(is_valid_ip(" 192.0.2.10 "))

    def test_ipv4_boundary_addresses(self):
        """VAL-011: Accept valid IPv4 boundary addresses."""
        for address in ("0.0.0.0", "255.255.255.255"):
            with self.subTest(address=address):
                self.assertTrue(is_valid_ip(address))

    def test_ipv6_boundary_addresses(self):
        """VAL-012: Accept valid IPv6 boundary addresses."""
        for address in (
            "::",
            "ffff:ffff:ffff:ffff:ffff:ffff:ffff:ffff",
        ):
            with self.subTest(address=address):
                self.assertTrue(is_valid_ip(address))


class TestFileReading(unittest.TestCase):
    """Test IP address input file reading."""

    def setUp(self):
        """Create an isolated temporary testing directory."""
        temp_dir = TemporaryDirectory()
        self.addCleanup(temp_dir.cleanup)
        self.test_path = Path(temp_dir.name)

    def test_sample_allow_list(self):
        """READ-001: Read the original sample allow list."""
        entries = read_ip_file(SAMPLE_PATH / "allow_list.txt")

        self.assertEqual(len(entries), 10)
        self.assertEqual(entries.count("192.0.2.20"), 2)

    def test_sample_removal_list(self):
        """READ-002: Read the original sample removal list."""
        entries = read_ip_file(SAMPLE_PATH / "remove_list.txt")

        self.assertEqual(len(entries), 4)
        self.assertIn("192.0.2.20", entries)

    def test_address_order_preservation(self):
        """READ-003: Preserve the original address order."""
        entries = [
            "203.0.113.40",
            "192.0.2.10",
            "198.51.100.25",
        ]

        input_file = self.test_path / "ordered.txt"
        input_file.write_text(
            "\n".join(entries),
            encoding="utf-8",
        )

        self.assertEqual(read_ip_file(input_file), entries)

    def test_empty_file(self):
        """READ-004: Return an empty list for an empty file."""
        input_file = self.test_path / "empty.txt"
        input_file.write_text("", encoding="utf-8")

        self.assertEqual(read_ip_file(input_file), [])

    def test_whitespace_only_file(self):
        """READ-005: Handle whitespace-only input."""
        input_file = self.test_path / "whitespace.txt"
        input_file.write_text(" \n\t\n ", encoding="utf-8")

        self.assertEqual(read_ip_file(input_file), [])

    def test_mixed_whitespace_separators(self):
        """READ-006: Handle spaces, tabs and newlines."""
        input_file = self.test_path / "mixed_whitespace.txt"
        input_file.write_text(
            "192.0.2.10\t192.0.2.20\n 198.51.100.25",
            encoding="utf-8",
        )

        self.assertEqual(
            read_ip_file(input_file),
            [
                "192.0.2.10",
                "192.0.2.20",
                "198.51.100.25",
            ],
        )

    def test_utf8_encoding(self):
        """READ-007: Read UTF-8 encoded text."""
        input_file = self.test_path / "utf8.txt"
        input_file.write_text(
            "192.0.2.10\n2001:db8::1",
            encoding="utf-8",
        )

        self.assertEqual(
            read_ip_file(input_file),
            ["192.0.2.10", "2001:db8::1"],
        )

    def test_utf8_bom_encoding(self):
        """READ-008: Handle a UTF-8 byte order mark."""
        input_file = self.test_path / "utf8_bom.txt"
        input_file.write_text(
            "192.0.2.10\n2001:db8::1",
            encoding="utf-8-sig",
        )

        self.assertEqual(
            read_ip_file(input_file),
            ["192.0.2.10", "2001:db8::1"],
        )

    def test_duplicate_address_preservation(self):
        """READ-009: Preserve duplicate input entries."""
        input_file = self.test_path / "duplicates.txt"
        input_file.write_text(
            "192.0.2.10\n192.0.2.10\n192.0.2.20",
            encoding="utf-8",
        )

        self.assertEqual(
            read_ip_file(input_file),
            ["192.0.2.10", "192.0.2.10", "192.0.2.20"],
        )

    def test_string_path(self):
        """READ-010: Accept a string file path."""
        input_file = self.test_path / "string_path.txt"
        input_file.write_text(
            "192.0.2.10",
            encoding="utf-8",
        )

        self.assertEqual(
            read_ip_file(str(input_file)),
            ["192.0.2.10"],
        )

    def test_missing_file(self):
        """READ-011: Raise an error for a missing file."""
        input_file = self.test_path / "missing.txt"

        with self.assertRaises(FileNotFoundError):
            read_ip_file(input_file)

    def test_invalid_encoding(self):
        """READ-012: Reject invalid UTF-8 encoding."""
        input_file = self.test_path / "invalid_encoding.txt"
        input_file.write_bytes(b"192.0.2.10\n\xff\xfe\xfa")

        with self.assertRaises(UnicodeDecodeError):
            read_ip_file(input_file)

    def test_directory_as_input(self):
        """READ-013: Reject a directory as an input file."""
        with self.assertRaises(OSError):
            read_ip_file(self.test_path)

    def test_sample_file_integrity(self):
        """READ-014: Preserve the original sample files."""
        sample_files = [
            SAMPLE_PATH / "allow_list.txt",
            SAMPLE_PATH / "remove_list.txt",
            SAMPLE_PATH / "expected_allow_list.txt",
        ]

        hashes_before = {
            file.name: sha256(file.read_bytes()).hexdigest()
            for file in sample_files
        }

        for file in sample_files:
            read_ip_file(file)

        hashes_after = {
            file.name: sha256(file.read_bytes()).hexdigest()
            for file in sample_files
        }

        self.assertEqual(hashes_before, hashes_after)


class TestIPFiltering(unittest.TestCase):
    """Test enhanced IP address filtering."""

    def test_baseline_dataset(self):
        """FILTER-001: Match the expected baseline output."""
        allow_entries = read_ip_file(
            SAMPLE_PATH / "allow_list.txt"
        )
        remove_entries = read_ip_file(
            SAMPLE_PATH / "remove_list.txt"
        )
        expected_entries = read_ip_file(
            SAMPLE_PATH / "expected_allow_list.txt"
        )

        self.assertEqual(
            filter_ip_addresses(allow_entries, remove_entries),
            expected_entries,
        )

    def test_single_address_removal(self):
        """FILTER-002: Remove a single designated address."""
        allow_entries = [
            "192.0.2.10",
            "192.0.2.20",
            "192.0.2.30",
        ]

        self.assertEqual(
            filter_ip_addresses(
                allow_entries,
                ["192.0.2.20"],
            ),
            ["192.0.2.10", "192.0.2.30"],
        )

    def test_multiple_address_removal(self):
        """FILTER-003: Remove multiple designated addresses."""
        allow_entries = [
            "192.0.2.10",
            "192.0.2.20",
            "192.0.2.30",
        ]

        self.assertEqual(
            filter_ip_addresses(
                allow_entries,
                ["192.0.2.10", "192.0.2.30"],
            ),
            ["192.0.2.20"],
        )

    def test_complete_duplicate_removal(self):
        """FILTER-004: Remove every occurrence of an address."""
        allow_entries = [
            "192.0.2.20",
            "192.0.2.10",
            "192.0.2.20",
            "192.0.2.30",
            "192.0.2.20",
        ]

        result = filter_ip_addresses(
            allow_entries,
            ["192.0.2.20"],
        )

        self.assertEqual(
            result,
            ["192.0.2.10", "192.0.2.30"],
        )
        self.assertNotIn("192.0.2.20", result)

    def test_duplicate_removal_entries(self):
        """FILTER-005: Handle duplicate removal entries."""
        self.assertEqual(
            filter_ip_addresses(
                ["192.0.2.10", "192.0.2.20"],
                ["192.0.2.20", "192.0.2.20"],
            ),
            ["192.0.2.10"],
        )

    def test_unmatched_removal_addresses(self):
        """FILTER-006: Handle addresses not in the allow list."""
        allow_entries = [
            "192.0.2.10",
            "192.0.2.20",
        ]

        self.assertEqual(
            filter_ip_addresses(
                allow_entries,
                ["203.0.113.99"],
            ),
            allow_entries,
        )

    def test_remaining_address_order(self):
        """FILTER-007: Preserve remaining address order."""
        allow_entries = [
            "203.0.113.40",
            "192.0.2.20",
            "198.51.100.25",
            "192.0.2.10",
        ]

        self.assertEqual(
            filter_ip_addresses(
                allow_entries,
                ["192.0.2.20"],
            ),
            [
                "203.0.113.40",
                "198.51.100.25",
                "192.0.2.10",
            ],
        )

    def test_empty_removal_list(self):
        """FILTER-008: Preserve entries when removals are empty."""
        allow_entries = [
            "192.0.2.10",
            "192.0.2.20",
        ]

        self.assertEqual(
            filter_ip_addresses(allow_entries, []),
            allow_entries,
        )

    def test_empty_allow_list(self):
        """FILTER-009: Handle an empty allow list."""
        self.assertEqual(
            filter_ip_addresses([], ["192.0.2.10"]),
            [],
        )

    def test_complete_allow_list_removal(self):
        """FILTER-010: Remove all allow list entries."""
        allow_entries = [
            "192.0.2.10",
            "192.0.2.20",
        ]

        self.assertEqual(
            filter_ip_addresses(
                allow_entries,
                allow_entries.copy(),
            ),
            [],
        )

    def test_both_lists_empty(self):
        """FILTER-011: Handle two empty lists."""
        self.assertEqual(
            filter_ip_addresses([], []),
            [],
        )

    def test_equivalent_ipv6_addresses(self):
        """FILTER-012: Match equivalent IPv6 representations."""
        allow_entries = [
            "2001:db8::1",
            "2001:db8::2",
        ]

        remove_entries = [
            "2001:0db8:0000:0000:0000:0000:0000:0001",
        ]

        self.assertEqual(
            filter_ip_addresses(
                allow_entries,
                remove_entries,
            ),
            ["2001:db8::2"],
        )

    def test_mixed_ipv4_ipv6_addresses(self):
        """FILTER-013: Filter mixed IPv4 and IPv6 addresses."""
        allow_entries = [
            "192.0.2.10",
            "2001:db8::1",
            "192.0.2.20",
            "2001:db8::2",
        ]

        self.assertEqual(
            filter_ip_addresses(
                allow_entries,
                ["192.0.2.10", "2001:db8::2"],
            ),
            ["2001:db8::1", "192.0.2.20"],
        )

    def test_invalid_allow_address(self):
        """FILTER-014: Reject an invalid allow list address."""
        with self.assertRaises(ValueError):
            filter_ip_addresses(
                ["192.0.2.10", "invalid-ip"],
                ["192.0.2.10"],
            )

    def test_invalid_removal_address(self):
        """FILTER-015: Reject an invalid removal address."""
        with self.assertRaises(ValueError):
            filter_ip_addresses(
                ["192.0.2.10"],
                ["999.0.2.10"],
            )

    def test_original_list_preservation(self):
        """FILTER-016: Preserve both original input lists."""
        allow_entries = [
            "192.0.2.10",
            "192.0.2.20",
            "192.0.2.20",
        ]

        remove_entries = ["192.0.2.20"]

        allow_copy = allow_entries.copy()
        remove_copy = remove_entries.copy()

        result = filter_ip_addresses(
            allow_entries,
            remove_entries,
        )

        self.assertEqual(allow_entries, allow_copy)
        self.assertEqual(remove_entries, remove_copy)
        self.assertIsNot(result, allow_entries)

    def test_retained_duplicate_preservation(self):
        """FILTER-017: Preserve duplicates not marked for removal."""
        allow_entries = [
            "192.0.2.10",
            "192.0.2.20",
            "192.0.2.10",
        ]

        self.assertEqual(
            filter_ip_addresses(
                allow_entries,
                ["192.0.2.20"],
            ),
            ["192.0.2.10", "192.0.2.10"],
        )


class TestFileWriting(unittest.TestCase):
    """Test IP address output file writing."""

    def setUp(self):
        """Create an isolated temporary test directory."""
        self.temp_dir = TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)
        self.test_path = Path(self.temp_dir.name)

        self.test_entries = [
            "192.0.2.10",
            "192.0.2.30",
            "198.51.100.25",
        ]

    def test_output_file_creation(self):
        """WRT-001: Create a new output file."""
        output_file = self.test_path / "output.txt"

        self.assertFalse(output_file.exists())

        write_ip_file(output_file, self.test_entries)

        self.assertTrue(output_file.exists())
        self.assertTrue(output_file.is_file())

    def test_correct_output_contents(self):
        """WRT-002: Write the expected output contents."""
        output_file = self.test_path / "output.txt"

        write_ip_file(output_file, self.test_entries)

        self.assertEqual(
            output_file.read_text(encoding="utf-8"),
            "\n".join(self.test_entries),
        )

    def test_address_order_preservation(self):
        """WRT-003: Preserve the supplied address order."""
        output_file = self.test_path / "output.txt"

        entries = [
            "203.0.113.40",
            "192.0.2.10",
            "198.51.100.25",
        ]

        write_ip_file(output_file, entries)

        self.assertEqual(
            read_ip_file(output_file),
            entries,
        )

    def test_utf8_encoding(self):
        """WRT-004: Write UTF-8 output without a BOM."""
        output_file = self.test_path / "output.txt"

        write_ip_file(output_file, self.test_entries)

        actual_bytes = output_file.read_bytes()

        expected_bytes = (
            "\n".join(self.test_entries)
            .encode("utf-8")
        )

        normalized_bytes = actual_bytes.replace(
            b"\r\n",
            b"\n",
        )

        self.assertEqual(
            normalized_bytes,
            expected_bytes,
        )

        self.assertFalse(
            actual_bytes.startswith(b"\xef\xbb\xbf")
        )

    def test_empty_list_handling(self):
        """WRT-005: Create an empty output file."""
        output_file = self.test_path / "empty.txt"

        write_ip_file(output_file, [])

        self.assertTrue(output_file.exists())
        self.assertEqual(output_file.stat().st_size, 0)
        self.assertEqual(read_ip_file(output_file), [])

    def test_existing_output_overwrite(self):
        """WRT-006: Replace existing output contents."""
        output_file = self.test_path / "output.txt"

        write_ip_file(output_file, self.test_entries)

        replacement_entries = ["203.0.113.40"]

        write_ip_file(
            output_file,
            replacement_entries,
        )

        self.assertEqual(
            read_ip_file(output_file),
            replacement_entries,
        )

    def test_ipv4_ipv6_output(self):
        """WRT-007: Write mixed IPv4 and IPv6 entries."""
        output_file = self.test_path / "mixed.txt"

        entries = [
            "192.0.2.10",
            "2001:db8::1",
            "203.0.113.40",
            "2001:db8::2",
        ]

        write_ip_file(output_file, entries)

        self.assertEqual(
            read_ip_file(output_file),
            entries,
        )

    def test_string_path_compatibility(self):
        """WRT-008: Accept a string output file path."""
        output_file = self.test_path / "string_path.txt"

        write_ip_file(
            str(output_file),
            self.test_entries,
        )

        self.assertEqual(
            read_ip_file(output_file),
            self.test_entries,
        )

    def test_missing_parent_directory(self):
        """WRT-009: Reject a missing parent directory."""
        missing_parent = (
            self.test_path / "nonexistent_folder"
        )

        output_file = missing_parent / "output.txt"

        with self.assertRaises(FileNotFoundError):
            write_ip_file(
                output_file,
                self.test_entries,
            )

        self.assertFalse(missing_parent.exists())
        self.assertFalse(output_file.exists())

    def test_function_return_value(self):
        """WRT-010: Return None after writing."""
        output_file = self.test_path / "output.txt"

        result = write_ip_file(
            output_file,
            self.test_entries,
        )

        self.assertIsNone(result)

    def test_input_list_preservation(self):
        """WRT-011: Preserve the supplied input list."""
        output_file = self.test_path / "output.txt"

        original_entries = self.test_entries.copy()

        write_ip_file(
            output_file,
            self.test_entries,
        )

        self.assertEqual(
            self.test_entries,
            original_entries,
        )

    def test_sample_file_integrity(self):
        """WRT-012: Preserve the original sample files."""
        hashes_before = {
            file.name: sha256(file.read_bytes()).hexdigest()
            for file in SAMPLE_PATH.glob("*.txt")
        }

        self.assertEqual(len(hashes_before), 3)

        output_file = self.test_path / "output.txt"

        write_ip_file(
            output_file,
            self.test_entries,
        )

        hashes_after = {
            file.name: sha256(file.read_bytes()).hexdigest()
            for file in SAMPLE_PATH.glob("*.txt")
        }

        self.assertEqual(hashes_before, hashes_after)


class TestExecutionSummary(unittest.TestCase):
    """Test execution summary generation."""

    def setUp(self):
        """Load the original synthetic sample dataset."""
        self.allow_entries = read_ip_file(
            SAMPLE_PATH / "allow_list.txt"
        )

        self.remove_entries = read_ip_file(
            SAMPLE_PATH / "remove_list.txt"
        )

        self.filtered_entries = filter_ip_addresses(
            self.allow_entries,
            self.remove_entries,
        )

    def test_baseline_summary(self):
        """SUM-001: Generate the expected baseline summary."""
        summary = generate_execution_summary(
            self.allow_entries,
            self.remove_entries,
            self.filtered_entries,
        )

        self.assertEqual(
            summary,
            {
                "original_entries": 10,
                "removal_list_entries": 4,
                "unique_removal_addresses": 4,
                "removed_entries": 4,
                "retained_entries": 6,
                "matched_removal_addresses": 3,
                "unmatched_removal_addresses": 1,
            },
        )

    def test_duplicate_removal_entries(self):
        """SUM-002: Distinguish total and unique removals."""
        removals = [
            "192.0.2.20",
            "192.0.2.20",
            "203.0.113.99",
        ]

        filtered = filter_ip_addresses(
            self.allow_entries,
            removals,
        )

        summary = generate_execution_summary(
            self.allow_entries,
            removals,
            filtered,
        )

        self.assertEqual(
            summary,
            {
                "original_entries": 10,
                "removal_list_entries": 3,
                "unique_removal_addresses": 2,
                "removed_entries": 2,
                "retained_entries": 8,
                "matched_removal_addresses": 1,
                "unmatched_removal_addresses": 1,
            },
        )

    def test_empty_removal_list(self):
        """SUM-003: Handle an empty removal list."""
        filtered = filter_ip_addresses(
            self.allow_entries,
            [],
        )

        summary = generate_execution_summary(
            self.allow_entries,
            [],
            filtered,
        )

        self.assertEqual(
            summary,
            {
                "original_entries": 10,
                "removal_list_entries": 0,
                "unique_removal_addresses": 0,
                "removed_entries": 0,
                "retained_entries": 10,
                "matched_removal_addresses": 0,
                "unmatched_removal_addresses": 0,
            },
        )

    def test_empty_allow_list(self):
        """SUM-004: Handle an empty allow list."""
        summary = generate_execution_summary(
            [],
            self.remove_entries,
            [],
        )

        self.assertEqual(
            summary,
            {
                "original_entries": 0,
                "removal_list_entries": 4,
                "unique_removal_addresses": 4,
                "removed_entries": 0,
                "retained_entries": 0,
                "matched_removal_addresses": 0,
                "unmatched_removal_addresses": 4,
            },
        )

    def test_complete_allow_list_removal(self):
        """SUM-005: Report complete removal of all entries."""
        summary = generate_execution_summary(
            self.allow_entries,
            self.allow_entries.copy(),
            [],
        )

        self.assertEqual(
            summary,
            {
                "original_entries": 10,
                "removal_list_entries": 10,
                "unique_removal_addresses": 9,
                "removed_entries": 10,
                "retained_entries": 0,
                "matched_removal_addresses": 9,
                "unmatched_removal_addresses": 0,
            },
        )

    def test_equivalent_ipv6_addresses(self):
        """SUM-006: Count equivalent IPv6 addresses once."""
        allow_entries = [
            "2001:db8::1",
            "2001:db8::2",
            "192.0.2.10",
        ]

        remove_entries = [
            "2001:0db8:0000:0000:0000:0000:0000:0001",
            "2001:db8::1",
        ]

        filtered = filter_ip_addresses(
            allow_entries,
            remove_entries,
        )

        summary = generate_execution_summary(
            allow_entries,
            remove_entries,
            filtered,
        )

        self.assertEqual(
            summary,
            {
                "original_entries": 3,
                "removal_list_entries": 2,
                "unique_removal_addresses": 1,
                "removed_entries": 1,
                "retained_entries": 2,
                "matched_removal_addresses": 1,
                "unmatched_removal_addresses": 0,
            },
        )

    def test_both_lists_empty(self):
        """SUM-007: Generate a summary for empty inputs."""
        summary = generate_execution_summary(
            [],
            [],
            [],
        )

        self.assertEqual(
            summary,
            {
                "original_entries": 0,
                "removal_list_entries": 0,
                "unique_removal_addresses": 0,
                "removed_entries": 0,
                "retained_entries": 0,
                "matched_removal_addresses": 0,
                "unmatched_removal_addresses": 0,
            },
        )

    def test_unmatched_removal_addresses(self):
        """SUM-008: Report unmatched removal addresses."""
        allow_entries = [
            "192.0.2.10",
            "192.0.2.20",
        ]

        remove_entries = [
            "203.0.113.98",
            "203.0.113.99",
        ]

        filtered = filter_ip_addresses(
            allow_entries,
            remove_entries,
        )

        summary = generate_execution_summary(
            allow_entries,
            remove_entries,
            filtered,
        )

        self.assertEqual(
            summary,
            {
                "original_entries": 2,
                "removal_list_entries": 2,
                "unique_removal_addresses": 2,
                "removed_entries": 0,
                "retained_entries": 2,
                "matched_removal_addresses": 0,
                "unmatched_removal_addresses": 2,
            },
        )

    def test_invalid_allow_address(self):
        """SUM-009: Reject an invalid allow list address."""
        with self.assertRaises(ValueError):
            generate_execution_summary(
                ["192.0.2.10", "invalid-ip"],
                ["192.0.2.10"],
                [],
            )

    def test_invalid_ipv4_removal_address(self):
        """SUM-010: Reject an invalid IPv4 removal address."""
        with self.assertRaises(ValueError):
            generate_execution_summary(
                ["192.0.2.10"],
                ["999.0.2.10"],
                ["192.0.2.10"],
            )

    def test_invalid_ipv6_removal_address(self):
        """SUM-011: Reject an invalid IPv6 removal address."""
        with self.assertRaises(ValueError):
            generate_execution_summary(
                ["2001:db8::1"],
                ["2001:db8::gg"],
                ["2001:db8::1"],
            )

    def test_original_list_preservation(self):
        """SUM-012: Preserve all supplied input lists."""
        allow_copy = self.allow_entries.copy()
        remove_copy = self.remove_entries.copy()
        filtered_copy = self.filtered_entries.copy()

        generate_execution_summary(
            self.allow_entries,
            self.remove_entries,
            self.filtered_entries,
        )

        self.assertEqual(
            self.allow_entries,
            allow_copy,
        )

        self.assertEqual(
            self.remove_entries,
            remove_copy,
        )

        self.assertEqual(
            self.filtered_entries,
            filtered_copy,
        )

    def test_sample_file_integrity(self):
        """SUM-013: Preserve the original sample files."""
        hashes_before = {
            file.name: sha256(file.read_bytes()).hexdigest()
            for file in SAMPLE_PATH.glob("*.txt")
        }

        self.assertEqual(len(hashes_before), 3)

        generate_execution_summary(
            self.allow_entries,
            self.remove_entries,
            self.filtered_entries,
        )

        hashes_after = {
            file.name: sha256(file.read_bytes()).hexdigest()
            for file in SAMPLE_PATH.glob("*.txt")
        }

        self.assertEqual(hashes_before, hashes_after)

    def test_summary_structure(self):
        """SUM-014: Verify summary keys and integer values."""
        summary = generate_execution_summary(
            self.allow_entries,
            self.remove_entries,
            self.filtered_entries,
        )

        expected_keys = {
            "original_entries",
            "removal_list_entries",
            "unique_removal_addresses",
            "removed_entries",
            "retained_entries",
            "matched_removal_addresses",
            "unmatched_removal_addresses",
        }

        self.assertIsInstance(summary, dict)
        self.assertEqual(set(summary.keys()), expected_keys)

        for key, value in summary.items():
            with self.subTest(key=key):
                self.assertIs(type(value), int)
                self.assertGreaterEqual(value, 0)

        self.assertEqual(
            summary["original_entries"],
            summary["removed_entries"]
            + summary["retained_entries"],
        )

        self.assertEqual(
            summary["unique_removal_addresses"],
            summary["matched_removal_addresses"]
            + summary["unmatched_removal_addresses"],
        )


class TestIntegratedProcessing(unittest.TestCase):
    """Test the complete allow list processing workflow."""

    def setUp(self):
        """Create an isolated temporary testing environment."""
        self.temp_dir = TemporaryDirectory()
        self.addCleanup(self.temp_dir.cleanup)

        self.test_path = Path(self.temp_dir.name)

        self.allow_file = self.test_path / "allow_list.txt"
        self.remove_file = self.test_path / "remove_list.txt"
        self.output_file = self.test_path / "updated_allow_list.txt"

        copy2(
            SAMPLE_PATH / "allow_list.txt",
            self.allow_file,
        )

        copy2(
            SAMPLE_PATH / "remove_list.txt",
            self.remove_file,
        )

        self.allow_hash = sha256(
            self.allow_file.read_bytes()
        ).hexdigest()

        self.remove_hash = sha256(
            self.remove_file.read_bytes()
        ).hexdigest()

    def assert_inputs_preserved(self):
        """Verify that both original input files are unchanged."""
        self.assertEqual(
            sha256(self.allow_file.read_bytes()).hexdigest(),
            self.allow_hash,
        )

        self.assertEqual(
            sha256(self.remove_file.read_bytes()).hexdigest(),
            self.remove_hash,
        )

    def test_baseline_processing(self):
        """INT-001: Process the complete baseline dataset."""
        summary = process_allow_list(
            self.allow_file,
            self.remove_file,
            self.output_file,
        )

        self.assertTrue(self.output_file.is_file())

        self.assertEqual(
            read_ip_file(self.output_file),
            read_ip_file(
                SAMPLE_PATH / "expected_allow_list.txt"
            ),
        )

        self.assertEqual(
            summary,
            {
                "original_entries": 10,
                "removal_list_entries": 4,
                "unique_removal_addresses": 4,
                "removed_entries": 4,
                "retained_entries": 6,
                "matched_removal_addresses": 3,
                "unmatched_removal_addresses": 1,
            },
        )

        self.assert_inputs_preserved()

    def test_sample_file_integrity(self):
        """INT-002: Preserve all original sample files."""
        hashes_before = {
            file.name: sha256(file.read_bytes()).hexdigest()
            for file in SAMPLE_PATH.glob("*.txt")
        }

        self.assertEqual(len(hashes_before), 3)

        process_allow_list(
            SAMPLE_PATH / "allow_list.txt",
            SAMPLE_PATH / "remove_list.txt",
            self.output_file,
        )

        hashes_after = {
            file.name: sha256(file.read_bytes()).hexdigest()
            for file in SAMPLE_PATH.glob("*.txt")
        }

        self.assertEqual(hashes_before, hashes_after)

    def test_allow_list_overwrite_protection(self):
        """INT-003: Prevent overwriting the original allow list."""
        with self.assertRaises(ValueError):
            process_allow_list(
                self.allow_file,
                self.remove_file,
                self.allow_file,
            )

        self.assert_inputs_preserved()

    def test_removal_list_overwrite_protection(self):
        """INT-004: Prevent overwriting the original removal list."""
        with self.assertRaises(ValueError):
            process_allow_list(
                self.allow_file,
                self.remove_file,
                self.remove_file,
            )

        self.assert_inputs_preserved()

    def test_allow_list_hardlink_protection(self):
        """INT-005: Reject a hard link to the allow list."""
        hardlink = self.test_path / "allow_link.txt"

        try:
            link(self.allow_file, hardlink)
        except OSError as error:
            self.skipTest(f"Hard links unavailable: {error}")

        self.assertTrue(
            hardlink.samefile(self.allow_file)
        )

        with self.assertRaises(ValueError):
            process_allow_list(
                self.allow_file,
                self.remove_file,
                hardlink,
            )

        self.assert_inputs_preserved()

        self.assertEqual(
            sha256(hardlink.read_bytes()).hexdigest(),
            self.allow_hash,
        )

    def test_removal_list_hardlink_protection(self):
        """INT-006: Reject a hard link to the removal list."""
        hardlink = self.test_path / "remove_link.txt"

        try:
            link(self.remove_file, hardlink)
        except OSError as error:
            self.skipTest(f"Hard links unavailable: {error}")

        self.assertTrue(
            hardlink.samefile(self.remove_file)
        )

        with self.assertRaises(ValueError):
            process_allow_list(
                self.allow_file,
                self.remove_file,
                hardlink,
            )

        self.assert_inputs_preserved()

        self.assertEqual(
            sha256(hardlink.read_bytes()).hexdigest(),
            self.remove_hash,
        )

    def test_missing_allow_file(self):
        """INT-007: Reject a missing allow list file."""
        missing_file = self.test_path / "missing_allow.txt"

        with self.assertRaises(FileNotFoundError):
            process_allow_list(
                missing_file,
                self.remove_file,
                self.output_file,
            )

        self.assertFalse(self.output_file.exists())
        self.assert_inputs_preserved()

    def test_missing_removal_file(self):
        """INT-008: Reject a missing removal list file."""
        missing_file = self.test_path / "missing_remove.txt"

        with self.assertRaises(FileNotFoundError):
            process_allow_list(
                self.allow_file,
                missing_file,
                self.output_file,
            )

        self.assertFalse(self.output_file.exists())
        self.assert_inputs_preserved()

    def test_invalid_allow_address(self):
        """INT-009: Reject an invalid allow list address."""
        invalid_file = self.test_path / "invalid_allow.txt"

        invalid_file.write_text(
            "192.0.2.10\ninvalid-ip",
            encoding="utf-8",
        )

        original_bytes = invalid_file.read_bytes()

        with self.assertRaises(ValueError):
            process_allow_list(
                invalid_file,
                self.remove_file,
                self.output_file,
            )

        self.assertFalse(self.output_file.exists())
        self.assertEqual(
            invalid_file.read_bytes(),
            original_bytes,
        )

        self.assert_inputs_preserved()

    def test_invalid_removal_address(self):
        """INT-010: Reject an invalid removal list address."""
        invalid_file = self.test_path / "invalid_remove.txt"

        invalid_file.write_text(
            "192.0.2.20\n999.0.2.10",
            encoding="utf-8",
        )

        original_bytes = invalid_file.read_bytes()

        with self.assertRaises(ValueError):
            process_allow_list(
                self.allow_file,
                invalid_file,
                self.output_file,
            )

        self.assertFalse(self.output_file.exists())
        self.assertEqual(
            invalid_file.read_bytes(),
            original_bytes,
        )

        self.assert_inputs_preserved()

    def test_invalid_allow_encoding(self):
        """INT-011: Reject invalid allow list encoding."""
        invalid_file = self.test_path / "invalid_encoding.txt"

        original_bytes = b"192.0.2.10\n\xff\xfe\xfa"
        invalid_file.write_bytes(original_bytes)

        with self.assertRaises(UnicodeDecodeError):
            process_allow_list(
                invalid_file,
                self.remove_file,
                self.output_file,
            )

        self.assertFalse(self.output_file.exists())
        self.assertEqual(
            invalid_file.read_bytes(),
            original_bytes,
        )

        self.assert_inputs_preserved()

    def test_invalid_removal_encoding(self):
        """INT-012: Reject invalid removal list encoding."""
        invalid_file = self.test_path / "invalid_encoding.txt"

        original_bytes = b"192.0.2.20\n\xff\xfe\xfa"
        invalid_file.write_bytes(original_bytes)

        with self.assertRaises(UnicodeDecodeError):
            process_allow_list(
                self.allow_file,
                invalid_file,
                self.output_file,
            )

        self.assertFalse(self.output_file.exists())
        self.assertEqual(
            invalid_file.read_bytes(),
            original_bytes,
        )

        self.assert_inputs_preserved()

    def test_missing_output_parent(self):
        """INT-013: Reject a missing output parent directory."""
        missing_parent = self.test_path / "missing_folder"
        output = missing_parent / "output.txt"

        with self.assertRaises(FileNotFoundError):
            process_allow_list(
                self.allow_file,
                self.remove_file,
                output,
            )

        self.assertFalse(missing_parent.exists())
        self.assertFalse(output.exists())
        self.assert_inputs_preserved()

    def test_directory_as_output(self):
        """INT-014: Reject a directory supplied as output."""
        directory = self.test_path / "directory_output"
        directory.mkdir()

        with self.assertRaises(OSError):
            process_allow_list(
                self.allow_file,
                self.remove_file,
                directory,
            )

        self.assertTrue(directory.is_dir())
        self.assertEqual(list(directory.iterdir()), [])
        self.assert_inputs_preserved()

    def test_existing_output_preservation(self):
        """INT-015: Preserve existing output on input errors."""
        self.output_file.write_text(
            "192.0.2.100\n198.51.100.100",
            encoding="utf-8",
        )

        original_output = self.output_file.read_bytes()

        invalid_allow = self.test_path / "invalid_allow.txt"
        invalid_allow.write_text(
            "invalid-ip",
            encoding="utf-8",
        )

        invalid_remove = self.test_path / "invalid_remove.txt"
        invalid_remove.write_text(
            "999.0.2.10",
            encoding="utf-8",
        )

        missing_file = self.test_path / "missing.txt"

        invalid_encoding = self.test_path / "invalid_encoding.txt"
        invalid_encoding.write_bytes(b"\xff\xfe\xfa")

        cases = [
            (
                invalid_allow,
                self.remove_file,
                ValueError,
            ),
            (
                self.allow_file,
                invalid_remove,
                ValueError,
            ),
            (
                missing_file,
                self.remove_file,
                FileNotFoundError,
            ),
            (
                invalid_encoding,
                self.remove_file,
                UnicodeDecodeError,
            ),
        ]

        for allow, remove, error_type in cases:
            with self.subTest(allow=allow, remove=remove):
                with self.assertRaises(error_type):
                    process_allow_list(
                        allow,
                        remove,
                        self.output_file,
                    )

                self.assertEqual(
                    self.output_file.read_bytes(),
                    original_output,
                )

        self.assert_inputs_preserved()

    def assert_edge_case(
        self,
        original,
        removals,
        expected,
        expected_summary,
    ):
        """Execute and verify an isolated edge case."""
        allow = self.test_path / "edge_allow.txt"
        remove = self.test_path / "edge_remove.txt"

        allow.write_text(
            "\n".join(original),
            encoding="utf-8",
        )

        remove.write_text(
            "\n".join(removals),
            encoding="utf-8",
        )

        allow_before = allow.read_bytes()
        remove_before = remove.read_bytes()

        summary = process_allow_list(
            allow,
            remove,
            self.output_file,
        )

        self.assertTrue(self.output_file.is_file())

        self.assertEqual(
            read_ip_file(self.output_file),
            expected,
        )

        self.assertEqual(summary, expected_summary)
        self.assertEqual(allow.read_bytes(), allow_before)
        self.assertEqual(remove.read_bytes(), remove_before)

        if not expected:
            self.assertEqual(
                self.output_file.stat().st_size,
                0,
            )

        self.assert_inputs_preserved()

    def test_empty_removal_list(self):
        """INT-016: Preserve entries with an empty removal list."""
        self.assert_edge_case(
            ["192.0.2.10", "192.0.2.20"],
            [],
            ["192.0.2.10", "192.0.2.20"],
            {
                "original_entries": 2,
                "removal_list_entries": 0,
                "unique_removal_addresses": 0,
                "removed_entries": 0,
                "retained_entries": 2,
                "matched_removal_addresses": 0,
                "unmatched_removal_addresses": 0,
            },
        )

    def test_empty_allow_list(self):
        """INT-017: Process an empty allow list."""
        self.assert_edge_case(
            [],
            ["192.0.2.10"],
            [],
            {
                "original_entries": 0,
                "removal_list_entries": 1,
                "unique_removal_addresses": 1,
                "removed_entries": 0,
                "retained_entries": 0,
                "matched_removal_addresses": 0,
                "unmatched_removal_addresses": 1,
            },
        )

    def test_complete_address_removal(self):
        """INT-018: Remove every allow list entry."""
        self.assert_edge_case(
            ["192.0.2.10", "192.0.2.20"],
            ["192.0.2.10", "192.0.2.20"],
            [],
            {
                "original_entries": 2,
                "removal_list_entries": 2,
                "unique_removal_addresses": 2,
                "removed_entries": 2,
                "retained_entries": 0,
                "matched_removal_addresses": 2,
                "unmatched_removal_addresses": 0,
            },
        )

    def test_duplicate_address_removal(self):
        """INT-019: Remove all occurrences of designated addresses."""
        self.assert_edge_case(
            [
                "192.0.2.10",
                "192.0.2.10",
                "192.0.2.20",
            ],
            ["192.0.2.10", "192.0.2.10"],
            ["192.0.2.20"],
            {
                "original_entries": 3,
                "removal_list_entries": 2,
                "unique_removal_addresses": 1,
                "removed_entries": 2,
                "retained_entries": 1,
                "matched_removal_addresses": 1,
                "unmatched_removal_addresses": 0,
            },
        )

    def test_equivalent_ipv6_addresses(self):
        """INT-020: Process equivalent IPv6 representations."""
        self.assert_edge_case(
            [
                "2001:db8::1",
                "2001:db8::2",
                "192.0.2.10",
            ],
            [
                "2001:0db8:0000:0000:0000:0000:0000:0001",
            ],
            ["2001:db8::2", "192.0.2.10"],
            {
                "original_entries": 3,
                "removal_list_entries": 1,
                "unique_removal_addresses": 1,
                "removed_entries": 1,
                "retained_entries": 2,
                "matched_removal_addresses": 1,
                "unmatched_removal_addresses": 0,
            },
        )