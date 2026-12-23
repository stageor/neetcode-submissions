class Solution(object):
    def isNStraightHand(self, hand, groupSize):
        # every group needs exactly groupSize cards
        if len(hand) % groupSize != 0:
            return False

        copies_of_card = {}
        for card in hand:
            copies_of_card[card] = copies_of_card.get(card, 0) + 1

        # smallest card first: it can only be the START of a group
        for card in sorted(copies_of_card):
            groups_starting_here = copies_of_card[card]
            if groups_starting_here == 0:
                continue

            # each of those groups needs card, card+1, ..., card+groupSize-1
            for needed_card in range(card, card + groupSize):
                if copies_of_card.get(needed_card, 0) < groups_starting_here:
                    return False
                copies_of_card[needed_card] -= groups_starting_here

        return True