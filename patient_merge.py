class PatientRecord:
    def __init__(self, ssn, age, full_name):
        self.ssn = ssn
        self.age = age
        self.full_name = full_name


class ListNode:
    def __init__(self, patient):
        self.patient = patient
        self.next = None


def build_linked_list(records):
    head = None
    tail = None

    for record in records:
        if isinstance(record, PatientRecord):
            patient = record
        else:
            ssn, age, full_name = record
            patient = PatientRecord(ssn, age, full_name)

        node = ListNode(patient)

        if head is None:
            head = node
            tail = node
        else:
            tail.next = node
            tail = node

    return head


def linked_list_to_list(head):
    records = []
    current = head

    while current is not None:
        patient = current.patient
        records.append((patient.ssn, patient.age, patient.full_name))
        current = current.next

    return records


def merge_patient_lists(head1, head2):
    if head1 is None:
        return head2
    if head2 is None:
        return head1

    if head1.patient.ssn <= head2.patient.ssn:
        merged_head = head1
        head1 = head1.next
    else:
        merged_head = head2
        head2 = head2.next

    merged_tail = merged_head

    while head1 is not None and head2 is not None:
        if head1.patient.ssn < head2.patient.ssn:
            merged_tail.next = head1
            head1 = head1.next
            merged_tail = merged_tail.next
        elif head2.patient.ssn < head1.patient.ssn:
            merged_tail.next = head2
            head2 = head2.next
            merged_tail = merged_tail.next
        else:
            merged_tail.next = head1
            head1 = head1.next
            merged_tail = merged_tail.next

            merged_tail.next = head2
            head2 = head2.next
            merged_tail = merged_tail.next

    if head1 is not None:
        merged_tail.next = head1
    else:
        merged_tail.next = head2

    return merged_head
