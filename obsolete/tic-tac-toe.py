#!/usr/bin/env python3

import numpy as np
import random
import tensorflow as tf
from tensorflow import keras

# Tic-Tac-Toe game class
class TicTacToe:
    def __init__(self):
        self.board = np.zeros((3, 3), dtype=int)
        self.current_player = 1
        self.game_over = False

    def reset(self):
        self.board = np.zeros((3, 3), dtype=int)
        self.current_player = 1
        self.game_over = False

    def get_valid_moves(self):
        return list(zip(*np.where(self.board == 0)))

    def make_move(self, row, col):
        if self.board[row][col] == 0:
            self.board[row][col] = self.current_player

            if self.check_winner(self.current_player):
                self.game_over = True
            elif len(self.get_valid_moves()) == 0:
                self.game_over = True

            self.current_player = -self.current_player
            return True
        else:
            return False

    def check_winner(self, player):
        # Check rows and columns
        for i in range(3):
            if np.all(self.board[i] == player) or np.all(self.board[:, i] == player):
                return True

        # Check diagonals
        if np.all(np.diag(self.board) == player) or np.all(np.diag(np.fliplr(self.board)) == player):
            return True

        return False

    def print_board(self):
        symbols = {0: ' ', 1: 'X', -1: 'O'}
        for row in self.board:
            print("|", end="")
            for cell in row:
                print(symbols[cell], end="|")
            print()
        print()

# Neural Network-based Tic-Tac-Toe Engine
class TicTacToeEngine:
    def __init__(self):
        self.model = self.build_model()

    def build_model(self):
        model = keras.models.Sequential([
            keras.layers.Dense(128, activation='relu', input_shape=(9,)),
            keras.layers.Dense(64, activation='relu'),
            keras.layers.Dense(9, activation='softmax')
        ])

        model.compile(optimizer='adam',
                      loss='sparse_categorical_crossentropy',
                      metrics=['accuracy'])

        return model
    def make_move(self, game):
        valid_moves = game.get_valid_moves()

        # Randomly select a valid move for demonstration purposes
        move = random.choice(valid_moves)

        return move

# Main game loop
def play_game():
    game = TicTacToe()
    engine = TicTacToeEngine()

    while not game.game_over:
        if game.current_player == 1:
            # Human player's turn
            game.print_board()

            row = int(input("Enter row (0-2): "))
            col = int(input("Enter column (0-2): "))

            if not game.make_move(row, col):
                print("Invalid move! Try again.")
        else:
            # Neural network-based engine's turn
            move = engine.make_move(game)
            game.make_move(move[0], move[1])

    game.print_board()

    if game.check_winner(1):
        print("You won!")
    elif game.check_winner(-1):
        print("You lost!")
    else:
        print("It's a draw!")

# Start the game
play_game()