
# Project 03 — Linux File Permissions and Access Control

## Project Overview

This project was completed as part of the Google Cybersecurity Professional Certificate program. It demonstrates the use of Linux command-line tools to analyze, modify, and verify file and directory permissions within a simulated organizational environment.

The project focuses on authorization, discretionary access control, security configuration, and the principle of least privilege.

## Project Details

| Category | Description |
| --- | --- |
| Project Type | Guided cybersecurity coursework |
| Focus Area | Linux security and access control |
| Environment | Simulated Linux environment |
| Shell | Bash |
| User Account | `researcher2` |
| Group | `research_team` |
| Working Directory | `/home/researcher2/projects` |
| Primary Deliverable | File Permissions in Linux report |
| Security Principles | Authorization and least privilege |

## Project Scenario

A fictional organization's research team needed to review and update file and directory permissions to ensure that access levels aligned with organizational security policies.

Existing permission settings presented potential security risks, including unnecessary write access, inappropriate group permissions, and insufficient restrictions on archived files and directories.

The assignment involved inspecting the existing permissions, identifying access control concerns, applying permission changes, and reviewing the resulting configurations.

## Project Objectives

- Navigate the Linux file system using command-line tools.
- Inspect file and directory permissions.
- Interpret Linux permission strings.
- Identify unnecessary access privileges.
- Modify permissions using symbolic notation.
- Restrict access to archived files and directories.
- Verify permission changes using command output.
- Document security decisions and their outcomes.

## Linux Commands Used

| Command | Purpose |
| --- | --- |
| `pwd` | Display the current working directory. |
| `ls` | List directory contents. |
| `cd projects` | Navigate to the projects directory. |
| `ls -la` | Display detailed file information, including hidden files and permissions. |
| `chmod` | Modify file and directory permissions. |

The following commands were used to navigate to the project directory and inspect its contents:

```bash
pwd
ls
cd projects
ls -la
```

## Understanding Linux Permissions

Traditional Linux file permissions are organized into three access categories:

- User (owner)
- Group
- Others

Each category can be assigned read (`r`), write (`w`), and execute (`x`) permissions.

For example, the original permissions for `project_t.txt` were:

```text
-rw-rw-r--
```

| Component | Meaning |
| --- | --- |
| `-` | Regular file |
| `rw-` | Owner has read and write access |
| `rw-` | Group has read and write access |
| `r--` | Others have read-only access |

## Original Permission Settings

The original coursework provided the following file and directory permissions.

| File or Directory | Symbolic Permissions | Octal Equivalent |
| --- | --- | --- |
| `project_k.txt` | `-rw-rw-rw-` | `666` |
| `project_m.txt` | `-rw-r-----` | `640` |
| `project_r.txt` | `-rw-rw-r--` | `664` |
| `project_t.txt` | `-rw-rw-r--` | `664` |
| `.project_x.txt` | `-rw--w----` | `620` |
| `drafts/` | `drwx--x---` | `710` |

The octal equivalents were added during the subsequent technical review to provide additional context.

## Permission Modifications and Results

### 1. Remove Unnecessary Write Access

The organization's policy required that others should not have write access to project files.

```bash
chmod o-w project_k.txt
```

| Before | After |
| --- | --- |
| `-rw-rw-rw-` | `-rw-rw-r--` |
| `666` | `664` |

**Security impact:** Removed write permissions for others while preserving their read access and the existing owner and group permissions.

The command is documented in the original assignment summary, and the resulting permissions are visible in subsequent terminal screenshots.

### 2. Restrict Group Access

The original terminal screenshot demonstrates the removal of group read permissions from `project_m.txt`.

```bash
chmod g-r project_m.txt
```

| Before | After |
| --- | --- |
| `-rw-r-----` | `-rw-------` |
| `640` | `600` |

**Security impact:** Restricted the standard file permission bits to owner-only read and write access.

### 3. Protect an Archived Hidden File

The research team needed to remove write permissions from an archived file while ensuring that both the owner and group had read-only access.

```bash
chmod u-w,g-w,g+r .project_x.txt
```

| Before | After |
| --- | --- |
| `-rw--w----` | `-r--r-----` |
| `620` | `440` |

**Security impact:** Removed owner and group write permissions, preserved owner read access, and granted group read access.

### 4. Restrict Directory Access

The `drafts` directory required restricted access so that the owner retained access while the group no longer had traversal permissions.

```bash
chmod g-x drafts
```

| Before | After |
| --- | --- |
| `drwx--x---` | `drwx------` |
| `710` | `700` |

**Security impact:** Removed group traversal permissions while preserving the owner's existing permissions.

## Permission Verification

The following command was used throughout the assignment to inspect the resulting permission settings:

```bash
ls -la
```

The original coursework screenshots document the following final permission settings.

| File or Directory | Initial Mode | Final Mode | Result |
| --- | --- | --- | --- |
| `project_k.txt` | `666` | `664` | Others' write access removed |
| `project_m.txt` | `640` | `600` | Group read access removed |
| `project_r.txt` | `664` | `664` | Unchanged |
| `project_t.txt` | `664` | `664` | Unchanged |
| `.project_x.txt` | `620` | `440` | Owner and group read-only |
| `drafts/` | `710` | `700` | Owner-only standard permissions |

## Technical Review and Additional Considerations

The following considerations represent a subsequent technical review of the original coursework.

### Documentation Clarifications

- The original written explanation incorrectly associates the removal of others' write access with `project_m.txt`. The terminal evidence shows that `chmod g-r project_m.txt` removed group read access.
- The removal of others' write access applies to `project_k.txt`, as documented in the assignment summary.
- The project directory contains four visible files, one hidden file, and one subdirectory.
- The hidden file permission changes are shown as a combined symbolic command in the original terminal screenshot.
- File ownership was inspected through directory listings. No ownership modification using `chown` was demonstrated.

### Additional Security Concepts

| Security Concept | Technical Consideration |
| --- | --- |
| Least Privilege | Access permissions should be limited to those necessary for authorized activities. |
| Discretionary Access Control (DAC) | Traditional Linux permission bits provide access control through owner, group, and others categories. |
| Hidden Files | A leading period hides a file from ordinary listings but does not provide access protection. |
| Directory Read Permission | Allows listing directory entries. |
| Directory Write Permission | Allows modification of directory entries, generally requiring execute permission as well. |
| Directory Execute Permission | Allows directory traversal and access to known entries, subject to applicable permissions. |
| Octal Permissions | Represent read, write, and execute permissions using numeric values of 4, 2, and 1. |
| Permission Limitations | Removing write permissions does not make a file immutable or prevent privileged users from changing permissions. |

These additional explanations provide technical context without modifying the original coursework.

## Skills Demonstrated

- Linux command-line navigation
- Bash shell operations
- File and directory permission analysis
- File ownership and group identification
- Symbolic permission modification
- Hidden file identification
- Directory access restrictions
- Discretionary access control concepts
- Principle of least privilege
- Security configuration verification
- Technical documentation

## Project Outcome

Completed a structured Linux file permissions assessment that identified unnecessary access privileges, applied permission changes, and documented the resulting configurations.

The project demonstrates practical experience with Linux authorization, file system security, and permission management within a simulated environment.

## Project Documentation

| Document | Description |
| --- | --- |
| [File Permissions in Linux](Assignments/File%20permissions%20in%20Linux.pdf) | Completed assignment containing Linux commands, terminal screenshots, and permission analysis. |
| [Current File Permissions](Supporting%20Documents/Current%20file%20permissions.pdf) | Original reference document containing the initial file and directory permissions. |
| [Instructions for Including Linux Commands](Supporting%20Documents/Instructions%20for%20including%20Linux%20commands.pdf) | Original coursework instructions for documenting Linux commands. |

## Coursework Attribution

This project originated from guided coursework completed through the Google Cybersecurity Professional Certificate program.

The original assignment and supporting documentation have been preserved. Subsequent portfolio documentation includes technical clarifications, octal permission equivalents, and additional security concepts to demonstrate continued learning.

The commands were executed in an educational Linux environment. The subsequent technical review was based on the original coursework evidence and did not involve independently rerunning the lab.

---

[Return to Cybersecurity Portfolio](../README.md)
