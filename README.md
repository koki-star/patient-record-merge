# Patient Record Merge

## Project overview

This project merges two sorted linked lists of patient records into one sorted linked list. Each patient record stores an SSN, age, and full name.

## How the merge works

The program uses two pointers, one for each linked list. It compares the current SSNs, attaches the smaller node to the merged list, and moves forward. If the SSNs match, both records are kept in the final list.

## How to run tests

```bash
python -m unittest test_patient_merge.py
```

## Test case summary

- Test 1: alternating SSNs
- Test 2: spaced SSNs
- Test 3: duplicate SSNs are preserved
- Test 4: first list empty
- Test 5: second list empty
- Test 6: both lists empty

## Clarifying questions

- Are SSNs always valid and preformatted?
- Should duplicate SSNs be preserved?
- Can either linked list be empty?
- Should nodes be reused or recreated?

## Time complexity

O(n + m)

Each node is visited once.

## Space complexity

O(1) extra space when reusing nodes.
