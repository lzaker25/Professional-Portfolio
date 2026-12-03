
"""
Blackjack Game
A simple Python Blackjack game.
"""

import random


class Blackjack:
    def __init__(self):
        self.deck = []
        self.balance = 50
        self.bet = 0

    def create_deck(self):
        """Creates and shuffles a 52-card deck."""

        cards = [
            "2", "3", "4", "5", "6", "7", "8", "9", "10",
            "Jack", "Queen", "King", "Ace"
        ]

        self.deck = cards * 4
        random.shuffle(self.deck)

    def deal_card(self):
        """Deals one card from the deck."""

        return self.deck.pop()

    def calculate_score(self, hand):
        """Calculates the value of a hand."""

        score = 0
        aces = 0

        for card in hand:
            if card in ["Jack", "Queen", "King"]:
                score += 10
            elif card == "Ace":
                score += 11
                aces += 1
            else:
                score += int(card)

        while score > 21 and aces > 0:
            score -= 10
            aces -= 1

        return score

    def display_hand(self, hand, hide_dealer=False):
        """Displays the player's or dealer's cards."""

        if hide_dealer:
            print("[Hidden Card]", hand[1])
        else:
            print(*hand)
            print("Score:", self.calculate_score(hand))

    def play_round(self):
        """Plays one round of Blackjack."""

        self.create_deck()

        print("\nYour balance: $", self.balance)

        while True:
            try:
                self.bet = int(input("Enter your bet: $"))

                if 0 < self.bet <= self.balance:
                    break

                print("Invalid bet. Try again.")

            except ValueError:
                print("Enter a valid number.")

        player = [self.deal_card(), self.deal_card()]
        dealer = [self.deal_card(), self.deal_card()]

        print("\nYour cards:")
        self.display_hand(player)

        print("\nDealer's cards:")
        self.display_hand(dealer, True)

        player_score = self.calculate_score(player)
        dealer_score = self.calculate_score(dealer)

        # Check for initial Blackjack
        if player_score == 21 or dealer_score == 21:
            pass
        else:
            # Player's turn
            while player_score < 21:
                choice = input("\nHit or Stand? (h/s): ").lower()

                if choice == "h":
                    card = self.deal_card()
                    player.append(card)

                    print("\nYou drew:", card)

                    player_score = self.calculate_score(player)
                    print("Your score:", player_score)

                elif choice == "s":
                    break

                else:
                    print("Invalid choice.")

        # Dealer's turn
        player_score = self.calculate_score(player)

        if player_score <= 21:
            print("\nDealer's turn.")

            while dealer_score < 17:
                card = self.deal_card()
                dealer.append(card)

                print("Dealer drew:", card)

                dealer_score = self.calculate_score(dealer)

        # Display final hands
        print("\nFinal Results")

        print("Your cards:")
        self.display_hand(player)

        print("\nDealer's cards:")
        self.display_hand(dealer)

        # Determine winner
        if player_score > 21:
            print("\nYou busted! Dealer wins.")
            self.balance -= self.bet

        elif dealer_score > 21:
            print("\nDealer busted! You win!")
            self.balance += self.bet

        elif player_score > dealer_score:
            print("\nYou win!")
            self.balance += self.bet

        elif dealer_score > player_score:
            print("\nDealer wins!")
            self.balance -= self.bet

        else:
            print("\nIt's a tie!")

        print("\nYour balance: $", self.balance)

    def play(self):
        """Runs the game until the player quits."""

        print("=" * 35)
        print("       BLACKJACK GAME")
        print("=" * 35)

        while self.balance > 0:
            self.play_round()

            if self.balance <= 0:
                print("\nYou are out of money!")
                break

            again = input("\nPlay another round? (y/n): ").lower()

            if again != "y":
                break

        print("\nThanks for playing!")
        print("Final balance: $", self.balance)


def main():
    game = Blackjack()
    game.play()


if __name__ == "__main__":
    main()
