import unittest

from patient_merge import build_linked_list, linked_list_to_list, merge_patient_lists


class TestPatientMerge(unittest.TestCase):
    def test_merge_alternating_ssns(self):
        list1 = build_linked_list([
            (101, 25, "Alice Brown"),
            (103, 40, "Brian Clark"),
            (105, 31, "Carla Davis"),
        ])
        list2 = build_linked_list([
            (102, 29, "Daniel Evans"),
            (104, 37, "Emma Ford"),
            (106, 45, "Frank Green"),
        ])

        merged = merge_patient_lists(list1, list2)

        self.assertEqual(
            linked_list_to_list(merged),
            [
                (101, 25, "Alice Brown"),
                (102, 29, "Daniel Evans"),
                (103, 40, "Brian Clark"),
                (104, 37, "Emma Ford"),
                (105, 31, "Carla Davis"),
                (106, 45, "Frank Green"),
            ],
        )

    def test_merge_spaced_ssns(self):
        list1 = build_linked_list([
            (100, 22, "Grace Hall"),
            (200, 34, "Henry Ives"),
            (300, 47, "Isla Jones"),
        ])
        list2 = build_linked_list([
            (150, 28, "Jack King"),
            (250, 39, "Lena Moore"),
            (350, 51, "Noah Price"),
        ])

        merged = merge_patient_lists(list1, list2)

        self.assertEqual(
            linked_list_to_list(merged),
            [
                (100, 22, "Grace Hall"),
                (150, 28, "Jack King"),
                (200, 34, "Henry Ives"),
                (250, 39, "Lena Moore"),
                (300, 47, "Isla Jones"),
                (350, 51, "Noah Price"),
            ],
        )

    def test_merge_with_duplicate_ssns(self):
        list1 = build_linked_list([
            (111, 30, "Olivia Reed"),
            (222, 42, "Paul Scott"),
            (333, 36, "Quinn Turner"),
        ])
        list2 = build_linked_list([
            (111, 27, "Ruby White"),
            (222, 50, "Sam Young"),
            (444, 41, "Tina Adams"),
        ])

        merged = merge_patient_lists(list1, list2)

        self.assertEqual(
            linked_list_to_list(merged),
            [
                (111, 30, "Olivia Reed"),
                (111, 27, "Ruby White"),
                (222, 42, "Paul Scott"),
                (222, 50, "Sam Young"),
                (333, 36, "Quinn Turner"),
                (444, 41, "Tina Adams"),
            ],
        )

    def test_first_list_empty(self):
        list1 = build_linked_list([])
        list2 = build_linked_list([
            (101, 24, "Uma Baker"),
            (102, 26, "Victor Cole"),
        ])

        merged = merge_patient_lists(list1, list2)

        self.assertEqual(
            linked_list_to_list(merged),
            [
                (101, 24, "Uma Baker"),
                (102, 26, "Victor Cole"),
            ],
        )

    def test_second_list_empty(self):
        list1 = build_linked_list([
            (201, 33, "Wendy Diaz"),
            (202, 38, "Xavier Ellis"),
        ])
        list2 = build_linked_list([])

        merged = merge_patient_lists(list1, list2)

        self.assertEqual(
            linked_list_to_list(merged),
            [
                (201, 33, "Wendy Diaz"),
                (202, 38, "Xavier Ellis"),
            ],
        )

    def test_both_lists_empty(self):
        list1 = build_linked_list([])
        list2 = build_linked_list([])

        merged = merge_patient_lists(list1, list2)

        self.assertEqual(linked_list_to_list(merged), [])


if __name__ == "__main__":
    unittest.main()
