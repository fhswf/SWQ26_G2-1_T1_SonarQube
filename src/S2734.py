class MyClass(object):
    def __init__(self):
        self.message = 'Hello'







from typing import List

def search_first_number_without_break(elements: List[str]):
    for elt in elements:
        if elt.isnumeric():
            return elt

    raise ValueError("List does not contain any number")
