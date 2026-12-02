class Scorecard:

    def __init__(self) -> None:
        self.games = 0
        self.hands = 0

    def __str__(self) -> str:
        if self.games == 0:
            return "No games played."

        average = self.hands / self.games

        return f"Games: {self.games}, Average hands: {average:.2f}"

    def record_game_results(self, num_hands: int) -> None:
        self.games += 1
        self.hands += num_hands


if __name__ == "__main__":
    scorecard = Scorecard()

    scorecard.record_game_results(100)
    scorecard.record_game_results(200)
    scorecard.record_game_results(300)

    print(scorecard)