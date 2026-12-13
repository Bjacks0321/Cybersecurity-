
# Project 04 — SQL Query Filters

## Project Overview

This project demonstrates the application of Structured Query Language (SQL) to retrieve and filter organizational data in support of cybersecurity investigations and security update planning.

Using a simulated organizational database, I developed and executed six SQL queries to investigate login activity, identify failed authentication attempts, and retrieve employee records based on departmental and office location requirements.

The project demonstrates foundational SQL querying, logical filtering, pattern matching, security-related data analysis, and technical documentation.

## Coursework Attribution

| Category | Details |
|---|---|
| Program | Google Cybersecurity Professional Certificate |
| Platform | Coursera |
| Course | Course 4 — Tools of the Trade: Linux and SQL |
| Module | Module 4 — SQL |
| Portfolio Activity | Apply filters to SQL queries |
| Project Classification | Guided cybersecurity coursework |
| Environment | Simulated organizational database |

The original assignment and supporting documentation have been preserved. Additional technical observations made during the subsequent portfolio review are identified separately.

## Project Scenario

In this simulated scenario, I assumed the role of a security analyst responsible for investigating potential security incidents and identifying employee computers requiring security updates.

The organization required targeted retrieval of login activity and employee records to support its security operations.

The investigation consisted of six tasks:

1. Retrieve failed login attempts occurring after business hours.
2. Retrieve login attempts occurring on May 8 and May 9, 2022.
3. Retrieve login attempts originating outside Mexico.
4. Identify Marketing employees located in the East building.
5. Identify employees in the Finance or Sales departments.
6. Identify employees outside the Information Technology department.

## Project Objectives

- Retrieve targeted records from relational database tables.
- Apply SQL filtering conditions to security-related datasets.
- Investigate failed authentication attempts outside specified business hours.
- Filter login records using date and geographic criteria.
- Identify employee records based on department and office location.
- Apply logical operators and pattern matching.
- Support security investigations and security update planning.
- Document SQL queries, filtering logic, and execution results.

## Technical Environment

| Component | Description |
|---|---|
| Query Language | Structured Query Language (SQL) |
| Database Management System | MariaDB |
| Database | `organization` |
| Interface | MariaDB command-line interface |
| Source Tables | `log_in_attempts`, `employees` |
| Query Type | Read-only data retrieval |
| Execution Evidence | Original coursework command-line screenshots |

## Database Structure

The project uses two documented tables within the `organization` database.

### Login Attempts Table

**Table name:** `log_in_attempts`

This table contains authentication activity and associated login information.

| Column | Description |
|---|---|
| `event_id` | Login event identification number |
| `username` | Employee username |
| `login_date` | Date of the login attempt |
| `login_time` | Time of the login attempt |
| `country` | Country associated with the login attempt |
| `ip_address` | IP address of the employee's machine |
| `success` | Login outcome |

### Employees Table

**Table name:** `employees`

This table contains employee identification, device, department, and office information.

| Column | Description |
|---|---|
| `employee_id` | Employee identification number |
| `device_id` | Device identification number |
| `username` | Employee username |
| `department` | Employee department |
| `office` | Employee office location |

Both tables contain a `username` column. However, SQL joins and formal foreign-key relationships were not demonstrated in this assignment.

## SQL Investigation and Implementation

The following six queries are preserved from the original coursework. Formatting has been standardized for readability without changing their filtering logic.

### Query 1 — Retrieve After-Hours Failed Login Attempts

**Objective:** Identify unsuccessful login attempts occurring after 6:00 PM.

**Original SQL Query:**

```sql
SELECT *
FROM log_in_attempts
WHERE login_time > '18:00' AND success = FALSE;
```

**Technical Explanation:**

- `SELECT *` retrieves all columns from the selected table.
- `FROM log_in_attempts` identifies the source table.
- `WHERE` restricts the records returned by the query.
- `login_time > '18:00'` identifies login attempts occurring after 6:00 PM.
- `AND` requires both filtering conditions to be satisfied.
- `success = FALSE` identifies unsuccessful login attempts.

**Documented Result:** 19 matching records were returned in the original coursework environment.

**Security Relevance:** Supports the identification of failed authentication attempts outside specified business hours for further investigation.

### Query 2 — Retrieve Login Attempts on Specific Dates

**Objective:** Retrieve login activity occurring on May 9, 2022, and the immediately preceding day.

**Original SQL Query:**

```sql
SELECT *
FROM log_in_attempts
WHERE login_date = '2022-05-09' OR login_date = '2022-05-08';
```

**Technical Explanation:**

- The first condition identifies login attempts occurring on May 9, 2022.
- The second condition identifies login attempts occurring on May 8, 2022.
- The `OR` operator returns records satisfying either condition.

The query retrieves records from two specific dates rather than all dates preceding May 9, 2022.

**Documented Result:** The original execution screenshot displays login records associated with both specified dates. The complete result count is not visible.

**Security Relevance:** Supports the investigation of authentication activity associated with a known incident date and its preceding day.

### Query 3 — Retrieve Login Attempts Outside Mexico

**Objective:** Retrieve login attempts associated with countries other than Mexico.

**Original SQL Query:**

```sql
SELECT *
FROM log_in_attempts
WHERE NOT country LIKE 'MEX%';
```

**Technical Explanation:**

- `LIKE` performs pattern matching against the `country` column.
- The `%` wildcard matches zero or more characters following the specified prefix.
- The pattern `MEX%` accommodates country-value variations such as `MEX` and `MEXICO`.
- `NOT` negates the pattern-matching condition.

**Documented Result:** The original execution screenshot displays records associated with country values including `CAN`, `CANADA`, `US`, and `USA`. The complete result count is not visible.

**Security Relevance:** Supports geographic filtering of authentication activity for further investigation.

Geographic origin alone does not establish that a login attempt is malicious.

### Query 4 — Retrieve Marketing Employees in the East Building

**Objective:** Identify Marketing employees located in East building offices for targeted security update planning.

**Original SQL Query:**

```sql
SELECT *
FROM employees
WHERE department = 'Marketing' AND office LIKE 'East%';
```

**Technical Explanation:**

- `FROM employees` identifies the employee information table.
- `department = 'Marketing'` restricts results to Marketing employees.
- `office LIKE 'East%'` matches office locations beginning with `East`.
- `AND` requires both conditions to be satisfied.

**Documented Result:** Seven matching employee records were returned in the original coursework environment.

**Security Relevance:** Supports the identification of employees associated with a specific department and physical office location for targeted security updates.

### Query 5 — Retrieve Finance or Sales Employees

**Objective:** Identify employees in either the Finance or Sales department for security update planning.

**Original SQL Query:**

```sql
SELECT *
FROM employees
WHERE department = 'Finance' OR department = 'Sales';
```

**Technical Explanation:**

- The first condition identifies employees in the Finance department.
- The second condition identifies employees in the Sales department.
- The `OR` operator returns records satisfying either condition.

**Documented Result:** The original execution screenshot displays employee records from both departments. The complete result count is not visible.

**Security Relevance:** Supports department-based identification of employees requiring targeted security updates.

### Query 6 — Retrieve Employees Outside Information Technology

**Objective:** Identify employees outside the Information Technology department for a separate security update requirement.

**Original SQL Query:**

```sql
SELECT *
FROM employees
WHERE NOT department = 'Information Technology';
```

**Technical Explanation:**

- The equality comparison identifies records associated with the Information Technology department.
- The `NOT` operator negates the equality condition.
- Employees with known department values other than Information Technology are returned.

**Documented Result:** The original execution screenshot displays employees from other departments, including Marketing, Human Resources, Finance, and Sales. The complete result count is not visible.

**Security Relevance:** Supports the identification of employee groups requiring security updates based on departmental exclusion criteria.

## Results Summary

| Query | Investigation Task | Source Table | Documented Result Count |
|---|---|---|---|
| 1 | After-hours failed login attempts | `log_in_attempts` | 19 |
| 2 | Login attempts on May 8 and May 9, 2022 | `log_in_attempts` | Not visible |
| 3 | Login attempts outside Mexico | `log_in_attempts` | Not visible |
| 4 | Marketing employees in the East building | `employees` | 7 |
| 5 | Finance or Sales employees | `employees` | Not visible |
| 6 | Employees outside Information Technology | `employees` | Not visible |

All six queries are supported by original coursework execution screenshots.

The complete result counts for Queries 2, 3, 5, and 6 are not visible in the preserved documentation and have not been estimated.

## Skills Demonstrated

### SQL Querying and Filtering

- Structured Query Language (SQL)
- Relational database querying
- `SELECT`, `FROM`, and `WHERE` clauses
- Logical operators: `AND`, `OR`, and `NOT`
- Comparison operators: `=` and `>`
- Pattern-matching operator: `LIKE`
- Percentage (`%`) wildcard
- Date-based and time-based filtering
- Conditional data retrieval
- MariaDB command-line interaction

### Cybersecurity and Data Analysis

- Authentication activity analysis
- Failed login attempt filtering
- Incident-related date filtering
- Geographic filtering of login activity
- Department-based employee record retrieval
- Office location filtering
- Employee and device record identification
- Security update targeting
- Technical documentation and execution evidence

## Cybersecurity Applications

SQL provides security analysts with a method for retrieving and examining relevant information stored in relational databases.

The techniques demonstrated in this project support two primary cybersecurity use cases.

### Security Investigation

- Reviewing failed authentication attempts.
- Identifying activity outside specified business hours.
- Retrieving records associated with incident-related dates.
- Filtering authentication activity by geographic criteria.
- Identifying records requiring further investigation.

### Security Update Planning

- Identifying employees within specified departments.
- Retrieving employee and device information.
- Filtering records based on office locations.
- Identifying employee groups for targeted security updates.

These activities support security investigations and operational planning but do not independently establish confirmed threats or successful security update deployment.

## Subsequent Technical Review

The following observations and alternative query formulations were developed during a subsequent portfolio review.

They are separate from the original coursework and have not been independently executed against the original MariaDB database.

### Date and Time Filtering Boundaries

Query 1 uses the following comparison:

```sql
login_time > '18:00'
```

This excludes login attempts occurring at exactly 18:00:00 and includes attempts occurring after that time.

Query 2 retrieves login activity from May 8 and May 9, 2022, rather than all dates preceding the incident.

An alternative formulation using the `IN` operator is:

```sql
SELECT *
FROM log_in_attempts
WHERE login_date IN ('2022-05-08', '2022-05-09');
```

The `IN` operator provides a concise way to express multiple equality comparisons against the same column.

### Alternative Pattern-Matching Syntax

Query 3 can also be expressed using the following syntax:

```sql
SELECT *
FROM log_in_attempts
WHERE country NOT LIKE 'MEX%';
```

This expresses the same filtering condition as the original query.

Pattern-matching behavior may depend on database collation and the consistency of stored country values.

### Alternative Department Filtering

Query 5 can be expressed using the `IN` operator:

```sql
SELECT *
FROM employees
WHERE department IN ('Finance', 'Sales');
```

Query 6 can be expressed using the SQL inequality operator:

```sql
SELECT *
FROM employees
WHERE department <> 'Information Technology';
```

These alternatives provide different ways to express the original filtering requirements. Improved execution performance has not been established.

### SQL NULL Handling

SQL uses three-valued logic: `TRUE`, `FALSE`, and `UNKNOWN`.

A `WHERE` clause returns records only when its filtering condition evaluates to `TRUE`.

Consequently:

- A `NULL` country value does not automatically satisfy `NOT LIKE 'MEX%'`.
- A `NULL` department value does not automatically qualify as a non-IT department.
- Missing values should be evaluated separately when they are relevant to an investigation.

SQL provides the `IS NULL` and `IS NOT NULL` conditions for explicitly evaluating missing values.

### Device Identification and Data Quality

The original execution screenshot for Query 4 includes an employee record with a `NULL` device identifier.

Although the employee satisfies the department and office filtering requirements, the missing device identifier requires further verification before a device-specific security update can be planned.

An illustrative query for identifying matching employees with recorded device identifiers is:

```sql
SELECT employee_id, device_id, department, office
FROM employees
WHERE department = 'Marketing'
    AND office LIKE 'East%'
    AND device_id IS NOT NULL;
```

This alternative changes the original result set by excluding records with missing device identifiers.

Employees excluded by this condition would require separate investigation rather than being ignored.

### Data Minimization

All six original queries use `SELECT *` to retrieve every column from the selected table.

Although appropriate for the guided coursework, production security investigations should consider retrieving only the information necessary for the investigation.

For example:

```sql
SELECT event_id, username, login_date, login_time, success
FROM log_in_attempts
WHERE login_time > '18:00' AND success = FALSE;
```

Explicit column selection can reduce unnecessary data exposure while retaining information required for a specific analytical task.

The required columns depend on the investigation objectives.

### Security Investigation Limitations

The results of SQL filtering require additional context before security conclusions can be established.

- Failed authentication attempts may result from legitimate user errors.
- After-hours activity may be authorized.
- Geographic origin alone does not establish malicious activity.
- Missing employee or device information may require additional verification.
- Identifying employees for security updates does not establish that updates were deployed.

SQL filtering supports investigation and decision-making but does not independently establish compromise.

## Project Limitations

- The project was completed within a guided, simulated cybersecurity coursework environment.
- The original queries were reviewed using preserved assignment documentation and execution screenshots.
- The original MariaDB database was not independently accessed during the subsequent portfolio review.
- The six original queries were not independently rerun.
- Alternative SQL formulations were reviewed conceptually but were not independently executed.
- Complete result counts are unavailable for four of the six queries.
- Database column types, indexes, constraints, and formal table relationships were not independently verified.
- SQL joins, database administration, and database record modification were outside the documented assignment scope.
- Query execution performance and optimization were not independently evaluated.
- No production security incidents or actual security update deployments were performed as part of this project.

## Repository Structure and Supporting Documentation

```text
04-SQL-Query-Filters/
├── README.md
├── Assignments/
│   └── Apply filters to SQL queries.pdf
└── Supporting Documents/
    ├── Instructions for including SQL queries.pdf
    └── Table formats.pdf
```

### Original Coursework

- [Apply Filters to SQL Queries](Assignments/Apply%20filters%20to%20SQL%20queries.pdf)

### Supporting Documentation

- [Instructions for Including SQL Queries](Supporting%20Documents/Instructions%20for%20including%20SQL%20queries.pdf)
- [Table Formats](Supporting%20Documents/Table%20formats.pdf)

The original assignment contains the documented SQL queries, technical explanations, and execution screenshots.

The supporting documents provide the original assignment instructions and database table references.

## Project Conclusion

This project demonstrates the application of SQL filtering techniques to security-related data retrieval and analysis.

Through six documented queries, I applied logical operators, comparison operators, date and time filtering, and pattern matching to investigate authentication activity and identify employee records relevant to security update planning.

The project establishes a foundation in relational database querying and demonstrates how SQL can support cybersecurity investigations and security operations.

The subsequent technical review provides additional context regarding SQL NULL handling, alternative filtering syntax, data minimization, data quality, and the limitations of security-related query results.

---

[Return to Cybersecurity Portfolio](../README.md)
