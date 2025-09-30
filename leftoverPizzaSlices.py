
import math

def leftoverPizzaSlices(students: int, slicesPerStudent: int) -> int:
    numSlices = 8
    totalSlices = students * slicesPerStudent
    numPizzas = math.ceil(totalSlices / numSlices)
    leftoverSlices = (numPizzas * numSlices) - totalSlices
    return leftoverSlices

def testLeftoverPizzaSlices():
    print('Testing leftoverPizzaSlices()...', end='')
    assert(leftoverPizzaSlices(8, 1) == 0)
    assert(leftoverPizzaSlices(9, 1) == 7)
    assert(leftoverPizzaSlices(5, 4) == 4)
    assert(leftoverPizzaSlices(10, 2) == 4)
    assert(leftoverPizzaSlices(0, 0) == 0)
    assert(leftoverPizzaSlices(0, 3) == 0)
    assert(leftoverPizzaSlices(10, 0) == 0)
    assert(leftoverPizzaSlices(3, 4) == 4)
    print('Passed!')

def main():
    testLeftoverPizzaSlices()

main()