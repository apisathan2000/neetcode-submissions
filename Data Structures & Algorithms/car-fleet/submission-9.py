from typing import List


class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        # We pair position and speed , can do this using for loop too
        psPair = [(p, s) for p, s in zip(position, speed)]

        # Then we are reversing it, because we need to process cars that are closer to the target
        # Why ? ==> For example assume there are 3 cars named A, B, C
        # Target is 10, time to reach target from current position tx
        # Car A - (2, 4) = ta = (10-2)/4 = 2
        # Car B - (5, 2) = tb = (10-5)/2 = 2.5
        # Car C - (8, 2) = tc = (10-8)/2 = 1
        # If we start from Car A we wouldn't know whether Car A would catch up to either Car B or Car C because
        # we don't know the times of Car B and Car C
        # But if we start from car that is most closest to the target, we have two advantages
        # 1. No cars can pass it - meaning it will always reach target with other cars if other try to pass it
        # 2. We would have processed the cars that are ahead of them, in this case, we have no car ahead of C but
        # when we go to Car B we would have actually processed Car C and we would know its travel time and since we are at Car B
        # we would know Car B time too

        # The solution here is to use a stack
        # As we process cars we add the time they take to reach the target to that stack and compare this time
        # with the time of the car that is ahead of it
        # If the current car's time is shorter, then we pop the stack
        # Why pop ? --> the current car cannot pass the car that is ahead of it, hence it merges with the car ahead of it causing it to
        # travel with the reduced speed of the car that is ahead

        timeStack = []
        psPair.sort(reverse=True)
        for p, s in psPair:
            t = (target - p) / s
            timeStack.append(t)

            if len(timeStack) >= 2 and timeStack[-2] >= timeStack[-1]:
                timeStack.pop()

        return len(timeStack)