"""
Tic-Tac-Toe AI Game
AI player using Minimax algorithm. Unbeatable.
"""

import math


class TicTacToe:
    """Tic-Tac-Toe game with AI opponent."""

    def __init__(self):
        """Initialize empty board and game state."""
        self.board = [' ' for _ in range(9)]  # 9 positions (0-8)
        self.human = 'X'
        self.ai = 'O'
        self.game_over = False
        self.winner = None

    def print_board(self):
        """Display board in grid format."""
        print("\n")
        print(f" {self.board[0]} | {self.board[1]} | {self.board[2]}")
        print("---+---+---")
        print(f" {self.board[3]} | {self.board[4]} | {self.board[5]}")
        print("---+---+---")
        print(f" {self.board[6]} | {self.board[7]} | {self.board[8]}")
        print("\nPositions (0-8):")
        print(" 0 | 1 | 2")
        print("---+---+---")
        print(" 3 | 4 | 5")
        print("---+---+---")
        print(" 6 | 7 | 8")
        print()

    def is_winner(self, player):
        """Check if player wins. Return True/False."""
        win_combos = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],  # Rows
            [0, 3, 6], [1, 4, 7], [2, 5, 8],  # Columns
            [0, 4, 8], [2, 4, 6]  # Diagonals
        ]

        for combo in win_combos:
            if all(self.board[i] == player for i in combo):
                return True
        return False

    def is_board_full(self):
        """Check if board is full. Return True/False."""
        return ' ' not in self.board

    def get_available_moves(self):
        """Return list of empty positions."""
        return [i for i in range(9) if self.board[i] == ' ']

    def make_move(self, position, player):
        """Place player's mark at position."""
        if self.board[position] == ' ':
            self.board[position] = player
            return True
        return False

    def undo_move(self, position):
        """Remove mark from position (for Minimax backtracking)."""
        self.board[position] = ' '

    def is_game_over(self):
        """Check if game ended. Return True/False."""
        return self.is_winner(self.human) or self.is_winner(self.ai) or self.is_board_full()

    def evaluate(self):
        """
        Score board state:
        +10 = AI wins
        -10 = Human wins
        0 = Draw
        """
        if self.is_winner(self.ai):
            return 10
        elif self.is_winner(self.human):
            return -10
        else:
            return 0

    # ============ MINIMAX ALGORITHM ============

    def minimax(self, depth, is_maximizing):
        """
        Minimax algorithm. Find best move.

        Args:
            depth: Current search depth (for scoring)
            is_maximizing: True=AI's turn, False=Human's turn

        Returns:
            Score of best move

        How it works:
        1. If game over: return score
        2. If AI's turn (maximizing): pick highest score
        3. If human's turn (minimizing): pick lowest score
        4. Try all moves recursively
        5. Backtrack and return best score
        """

        # Terminal state (game over)
        if self.is_winner(self.ai):
            return 10 - depth  # Prefer faster wins
        if self.is_winner(self.human):
            return depth - 10  # Prefer slower losses
        if self.is_board_full():
            return 0  # Draw

        if is_maximizing:
            # AI's turn: maximize score
            best_score = -math.inf

            for move in self.get_available_moves():
                self.make_move(move, self.ai)
                score = self.minimax(depth + 1, False)
                self.undo_move(move)
                best_score = max(score, best_score)

            return best_score

        else:
            # Human's turn: minimize score
            best_score = math.inf

            for move in self.get_available_moves():
                self.make_move(move, self.human)
                score = self.minimax(depth + 1, True)
                self.undo_move(move)
                best_score = min(score, best_score)

            return best_score

    def get_best_move(self):
        """Find best move using Minimax. Return position (0-8)."""
        best_score = -math.inf
        best_move = None

        for move in self.get_available_moves():
            self.make_move(move, self.ai)
            score = self.minimax(0, False)
            self.undo_move(move)

            if score > best_score:
                best_score = score
                best_move = move

        return best_move

    # ============ ALPHA-BETA PRUNING ============

    def minimax_ab(self, depth, is_maximizing, alpha, beta):
        """
        Minimax with Alpha-Beta Pruning. Faster.

        Args:
            depth: Search depth
            is_maximizing: AI=True, Human=False
            alpha: Best score AI can guarantee
            beta: Best score Human can guarantee

        Returns:
            Score of position

        Optimization: Skip branches that can't improve result
        """

        # Terminal state
        if self.is_winner(self.ai):
            return 10 - depth
        if self.is_winner(self.human):
            return depth - 10
        if self.is_board_full():
            return 0

        if is_maximizing:
            # AI's turn: maximize
            best_score = -math.inf

            for move in self.get_available_moves():
                self.make_move(move, self.ai)
                score = self.minimax_ab(depth + 1, False, alpha, beta)
                self.undo_move(move)

                best_score = max(score, best_score)
                alpha = max(alpha, score)

                # Prune: beta cutoff (skip remaining branches)
                if beta <= alpha:
                    break

            return best_score

        else:
            # Human's turn: minimize
            best_score = math.inf

            for move in self.get_available_moves():
                self.make_move(move, self.human)
                score = self.minimax_ab(depth + 1, True, alpha, beta)
                self.undo_move(move)

                best_score = min(score, best_score)
                beta = min(beta, score)

                # Prune: alpha cutoff (skip remaining branches)
                if beta <= alpha:
                    break

            return best_score

    def get_best_move_ab(self):
        """Find best move using Minimax + Alpha-Beta. Return position."""
        best_score = -math.inf
        best_move = None

        for move in self.get_available_moves():
            self.make_move(move, self.ai)
            score = self.minimax_ab(0, False, -math.inf, math.inf)
            self.undo_move(move)

            if score > best_score:
                best_score = score
                best_move = move

        return best_move


class Game:
    """Game controller. Manage turns, display, end conditions."""

    def __init__(self, use_alpha_beta=True):
        """Initialize game. use_alpha_beta=True for faster AI."""
        self.game = TicTacToe()
        self.use_alpha_beta = use_alpha_beta
        self.move_count = 0

    def play(self):
        """Main game loop."""
        print("=" * 50)
        print("TIC-TAC-TOE AI")
        print("=" * 50)
        print("\nYou are X. AI is O.")
        print("AI uses Minimax", "with Alpha-Beta Pruning" if self.use_alpha_beta else "")

        self.game.print_board()

        while not self.game.is_game_over():
            # Human turn
            while True:
                try:
                    position = int(input("Your move (0-8): "))
                    if 0 <= position <= 8 and self.game.make_move(position, self.game.human):
                        self.move_count += 1
                        break
                    else:
                        print("Invalid move. Try again.")
                except ValueError:
                    print("Enter a number 0-8.")

            self.game.print_board()

            if self.game.is_game_over():
                break

            # AI turn
            print("AI thinking...")
            if self.use_alpha_beta:
                ai_move = self.game.get_best_move_ab()
            else:
                ai_move = self.game.get_best_move()

            self.game.make_move(ai_move, self.game.ai)
            self.move_count += 1
            print(f"AI played: {ai_move}")
            self.game.print_board()

        # Game over
        self.show_result()

    def show_result(self):
        """Display game result."""
        print("=" * 50)
        if self.game.is_winner(self.game.human):
            print("YOU WIN! 🎉")
        elif self.game.is_winner(self.game.ai):
            print("AI WINS! 🤖")
        else:
            print("DRAW! 🤝")
        print("=" * 50)
        print(f"Total moves: {self.move_count}")


def main():
    """Entry point."""
    while True:
        game = Game(use_alpha_beta=True)
        game.play()

        play_again = input("\nPlay again? (y/n): ").lower()
        if play_again != 'y':
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()