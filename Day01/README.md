# Day 1 · Investigate EBS encryption

**[Read the complete Day 1 lesson](LESSON.md)**

[Course roadmap](../README.md) · [Source code](day01_agent.py)

## Goal

Trace a request through a rule-based simulation. The controller checks for a keyword, retrieves four fictional volumes, filters the inventory and prints a report. All data stays local. This version makes no model or AWS calls.

## Run the lab

From the repository root, run the following command with Python 3.10 or later.

```powershell
python Day01/day01_agent.py
```

Enter `Find all unencrypted EBS volumes`.

```text
AWS SECURITY REPORT
Unencrypted volumes: 2
vol-002 | 200 GiB
vol-003 | 500 GiB
Total affected storage: 700 GiB
```

## Verify the result

| Volume | Encrypted | Size in GiB |
| --- | --- | ---: |
| vol-001 | Yes | 100 |
| vol-002 | No | 200 |
| vol-003 | No | 500 |
| vol-004 | Yes | 150 |

Only vol-002 and vol-003 match. Adding 200 and 500 gives 700 GiB.

## Test the limitation

Run the script again and ask `Which EBS disks have encryption disabled?` The response is `Unsupported request`. Both questions express the same intent, but only the first contains the word `unencrypted`.

Try `Show unencrypted S3 buckets`. The controller incorrectly returns an EBS report. A later agent should check both the resource type and the requested operation before selecting a tool.

## Practice

Extend the controller and check your results against the table. Keep the original query working.

- List encrypted volumes. Expect vol-001 and vol-004.
- List volumes strictly larger than 150 GiB. Expect vol-002 and vol-003.
- Sum all storage. Expect 950 GiB.
