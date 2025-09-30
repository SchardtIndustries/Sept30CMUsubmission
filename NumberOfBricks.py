def numberOfBricks(steps: int) -> int:
    totalBricks = 0
    for step in range(1, steps + 1):
        totalBricks += step
    return totalBricks

def testNumberOfBricks():
    print('Testing numberOfBricks()...', end='')
    assert(numberOfBricks(0) == 0)
    assert(numberOfBricks(1) == 1)
    assert(numberOfBricks(2) == 3)
    assert(numberOfBricks(3) == 6)
    assert(numberOfBricks(4) == 10)
    assert(numberOfBricks(10) == 55)
    print('Passed!')

def main():
    testNumberOfBricks()

main()