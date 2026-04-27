from shutil import move

import numpy as np

"""         self.board = [["r","n","k","b","q"],
                        ["p","p","p","p","p"],
                         ["-", "-", "-", "-", "-"],
                         ["P","P","P","P","P"],
                         ["R","N","K","B","Q"], 
                        ]"""

# TODO:
# - [ ] Tradutor de chess notation na classe Move

class Chess_gameState:
    def __init__(self):
        off = "o"
        self.board = [  off, off, off, off, off, off, off,
                    off, off, off, off, off, off, off,
                    off,"r","n","k","b","q",off,
                    off,"p","p","p","p","p",off,
                    off, "-", "-", "-", "-", "-",off,
                    off, "P","P","P","P","P",off,
                    off, "R","N","K","B","Q",off,
                    off, off, off, off, off, off, off,
                    off, off, off, off, off, off, off,]
       
        self.whiteToMove = True # Start with white moving
        self.symbol = {
            "o": "#",
            "-": ".",
            "P": "♙",      
            "N": "♘",
            "B": "♗",
            "R": "♖",
            "Q": "♕",
            "K": "♔",
            "p": "♟",
            "n": "♞",
            "b": "♝",
            "r": "♜",
            "q": "♛",
            "k": "♚"
        }
        self.type = {
            "o": "off",
            "-": "empty",
            "P": "pawn",      
            "N": "knight",
            "B": "bishop",
            "R": "rook",
            "Q": "queen",
            "K": "king",
            "p": "pawn",
            "n": "knight",
            "b": "bishop",
            "r": "rook",
            "q": "queen",
            "k": "king"
        }


        self.values = {
            "P": 1, # P
            "N": 3, # N
            "B": 3, # B
            "R": 5, # R
            "Q": 9, # Q
            "K": 100, # K
            "p": 1, # P
            "n": 3, # N
            "b": 3, # B
            "r": 5, # R
            "q": 9, # Q
            "k": 100, # K 
        }
        self.isWhite = {
            "P": True,  
            "N": True,
            "B": True,
            "R": True,
            "Q": True,
            "K": True,
            "p": False,
            "n": False,
            "b": False,
            "r": False,
            "q": False,
            "k": False
        }
        self.pieces = ["P", "N", "B", "R", "Q", "K", "p", "n", "b", "r", "q", "k"]
        self.not_pieces = [off, "-"]
        
        self.directions = {
            "P": [-6, -7, -8],
            "N": [-13, +13, -15, +15, -9, +9, -5, +5],
            "B": [+6, -6, +8, -8],
            "R": [+1, -1, +7, -7],
            "Q": [+6, -6, +8, -8, +1, -1, +7, -7],
            "K": [+1, -1, +7, -7, +6, -6, +8, -8],
            "p": [+6, +7, +8],
            "n": [-13, +13, -15, +15, -9, +9, -5, +5],
            "b": [+6, -6, +8, -8],
            "r": [+1, -1, +7, -7],
            "q": [+6, -6, +8, -8, +1, -1, +7, -7],
            "k": [+1, -1, +7, -7, +6, -6, +8, -8]
        }
        self.move_log = []

    def display_board(self):
        counter = 0
        board_display = ""
        for square in self.board:
            if counter % 7 == 0:
                board_display += "\n"
            if self.symbol[square] != "o":
                board_display += self.symbol[square] + " "
            counter += 1
        print(board_display)

    def get_score(self):
        return sum(
            self.values[cell]
            for cell in self.board
            if cell not in self.not_pieces and self.isWhite[cell] == self.isWhite
        )

    def generate_piece_moves(self, initial_location):
        piece_moves = []
        piece = self.board[initial_location]
        piece_type = self.type[piece]

        if piece_type in ["off", "empty"]:
            return piece_moves
        
        piece_directions = self.directions[piece]
        
        if piece_type == "pawn":
            front_square = initial_location + piece_directions[1]
            first_diagonal = initial_location + piece_directions[0]
            second_diagonal = initial_location + piece_directions[2]
            if self.board[front_square] in self.not_pieces: # If the square in front of the pawn is empty
                piece_moves.append(initial_location + piece_directions[1])

            attacking_squares = [first_diagonal, second_diagonal] # Squares that the pawn can attack
            attacking_pieces = [self.board[square] for square in attacking_squares] # What is located in those squares?

            for i in range(2):
                if attacking_pieces[i] in self.pieces:
                    if self.isWhite[attacking_pieces[i]] != self.isWhite[piece]:
                        piece_moves.append(attacking_squares[i])

        elif piece_type == "knight":
            possible_squares = [initial_location + possible_directions for possible_directions in piece_directions]
            for square in possible_squares:
                if self.board[square] != "o": # Not offboard
                    if self.board[square] == '-':  # Free square 
                        piece_moves.append(square)
                    elif self.isWhite[self.board[square]] != self.isWhite[piece]: # Enemy piece
                        piece_moves.append(square)
                
        elif piece_type == "king":
            possible_squares = [initial_location + possible_directions for possible_directions in piece_directions]
            for square in possible_squares:
                if self.board[square] != "o": # Not offboard
                    if self.board[square] == '-':  # Free square 
                        piece_moves.append(square)
                    elif self.isWhite[self.board[square]] != self.isWhite[piece]: # Enemy piece
                        piece_moves.append(square)
        else:
            for direction in piece_directions:
                square = initial_location + direction
                while True:
                    if self.board[square] == "-" or (self.board[square] in self.pieces and self.isWhite[self.board[square]] != self.isWhite[piece]):
                        piece_moves.append(square)
                        square += direction
                    else:
                        break


        return piece_moves

    def generate_attack_squares(self, initial_location):
        attack_squares = []
        moves = self.generate_piece_moves(initial_location)
        for move in moves:
            target = self.board[move]
            if target in self.pieces:
                attack_squares.append(move)
        return attack_squares


    def get_pretty_board(self):
        return [
            self.board[15:20],
            self.board[22:27],
            self.board[29:34],
            self.board[36:41],
            self.board[43:48],
        ]

    def undo_move(self):
        last_move = self.move_log[-1]
        self.board[last_move.start_position] = last_move.moved_piece
        self.board[last_move.final_position] = last_move.captured_piece
        return

    def make_move(self, move):
        if move.moved_piece in self.pieces and self.isWhite[move.moved_piece] == self.whiteToMove:
            self.board[move.start_position] = "-"
            self.board[move.final_position] = move.moved_piece
            self.move_log.append(Move)
            self.whiteToMove = not self.whiteToMove #change sides
            print("is white turn?" + str(self.whiteToMove))
        return


class Move:
    
    rank_to_row = {"1": 4, "2": 3, "3": 2, "4":1, "5":0}
    row_to_rank = {v:k for k,v in rank_to_row.items()}

    file_to_column = {"A":0, "B":1, "C":2, "D":3, "E":4}
    column_to_file = {v:k for k, v in file_to_column.items()}    


    def __init__(self, game_state: Chess_gameState, sq_init, sq_final):
        self.start_row = sq_init[0]
        self.start_col = sq_init[1]
        self.start_position = 7*self.start_row + self.start_col + 15
        
        self.final_row = sq_final[0]
        self.final_col = sq_final[1]
        self.final_position = 7*self.final_row + self.final_col + 15

        self.moved_piece = game_state.board[self.start_position]
        self.captured_piece = game_state.board[self.final_position]


        

    def coordinate_to_chess_notation(self):
        start_rank = self.row_to_rank[self.start_row]
        start_file = self.column_to_file[self.start_col]
        moved_piece_notation = self.moved_piece.upper()


game = Chess_gameState()
game.display_board()


