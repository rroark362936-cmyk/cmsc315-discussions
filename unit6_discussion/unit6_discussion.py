"""
====================================================
UNIT 6 DISCUSSION: Python Dictionaries as Hash Tables
====================================================

INSTRUCTIONS:
In this activity, you will work with Python dictionaries
to simulate the behavior of a hash table.

You will modify the provided starter code to demonstrate
common operations and explain key concepts.

Follow all TODO prompts in the code and ensure your output
clearly communicates what your program is doing at each step.

----------------------------------------------------
"""


def main():
    print("=== UNIT 6: DICTIONARIES AS HASH TABLES ===")

    # ===============================
    # TODO (Student): CREATE A HASH TABLE
    # ===============================
    #
    # Requirements:
    # 1. Create an empty dictionary.
    # 2. Add at least 5 key-value pairs.
    # 3. Add comments explaining how a dictionary
    #    behaves like a hash table.
    # 4. Display the contents of the dictionary.

    # Real-world scenario: SKU to stock quantity; dicts hash keys to bucket indices.
    inventory = {}
    inventory["P100"] = 15
    inventory["P200"] = 9
    inventory["P300"] = 24
    inventory["P400"] = 12
    inventory["P500"] = 7

    print("\n=== INSERT OPERATIONS ===")
    print("Inserted 5 SKU inventory records.")
    print("Inventory:", inventory)

    # ===============================
    # TODO (Student): LOOKUP OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Retrieve at least two existing keys.
    # 2. Clearly display the lookup results.
    # 3. Add meaningful comments to explain how the lookup works.

    # Hashing the key jumps directly to its bucket for O(1) average lookup.
    p100_qty = inventory["P100"]
    p300_qty = inventory["P300"]

    print("\n=== LOOKUP OPERATIONS ===")
    print("P100 quantity:", p100_qty)
    print("P300 quantity:", p300_qty)

    # ===============================
    # TODO (Student): UPDATE OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Update the value associated with an existing key.
    # 2. Display the dictionary before and after the update.
    # 3. Use comments to explain what happens when an existing key is assigned
    #    a new value.

    print("\n=== UPDATE OPERATIONS ===")
    print("Before update:", inventory)

    # Assigning to an existing key overwrites its value in place.
    inventory["P200"] = 18
    print("After update:", inventory)

    # ===============================
    # TODO (Student): DELETE OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Delete at least one key-value pair.
    # 2. Display the dictionary before and after deletion.
    # 3. Use comments to explain what happens when a key is removed.

    print("\n=== DELETE OPERATIONS ===")
    print("Before delete:", inventory)

    # Removing a key deletes its entry from the table.
    del inventory["P500"]
    print("After delete:", inventory)

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Lookup a missing key
    # - Delete a missing key safely
    # - Update a missing key
    # - Use an empty dictionary
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASES ===")

    # .get() returns None for a missing key instead of raising KeyError.
    print("Missing key lookup (.get):", inventory.get("P999"))

    # .pop(key, None) safely skips deletion when the key is missing.
    print("Missing key safe delete (.pop):", inventory.pop("P999", None))

    # Empty dictionary has no entries and returns None on missing lookup.
    empty_inventory = {}
    print("Empty dict lookup:", empty_inventory.get("P100"))


if __name__ == "__main__":
    main()
