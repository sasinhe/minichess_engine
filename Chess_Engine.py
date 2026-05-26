from shutil import move
from pprint import pprint
import copy

import numpy as np



# TODO:
# - [ ] Evitar recursão infinita ao checar por cheques + generate_piece moves (fica trocando infinitamente de lado na linha 314)
# - [ ] Tradutor de chess notation na classe Move
# - [ ] Implementar fórmula -> tabuleiro

file_to_column = {"A": 1, "B": 2, "C": 3, "D": 4, "E": 5}
column_to_file = {v: k for k, v in file_to_column.items()}

def ShowVariable(**kwargs):
    for name, value in kwargs.items():
        print(f"{name} = {value}")
    return

def IndextoRankFile(cell: int):
    y = abs(cell // 7 - 7)  
    x = cell % 7 
    return (x, y)

def GetNotation(cell: int):
    (column, rank) = IndextoRankFile(cell)
    return f'{column_to_file[column]}{rank}'

class Chess_gameState:
    def __init__(self):
        off = "o"
        self.board = [
            off,
            off,
            off,
            off,
            off,
            off,
            off,
            off,
            off,
            off,
            off,
            off,
            off,
            off,
            off,
            "r",
            "n",
            "k",
            "b",
            "q",
            off,
            off,
            "p",
            "p",
            "p",
            "p",
            "p",
            off,
            off,
            "-",
            "-",
            "-",
            "-",
            "-",
            off,
            off,
            "P",
            "P",
            "P",
            "P",
            "P",
            off,
            off,
            "R",
            "N",
            "K",
            "B",
            "Q",
            off,
            off,
            off,
            off,
            off,
            off,
            off,
            off,
            off,
            off,
            off,
            off,
            off,
            off,
            off,
        ]

        self.is_in_check = {"Black": False, "White": False}

        self.white_to_move = True  # Start with white moving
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
            "k": "♚",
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
            "k": "king",
        }

        self.values = {
            "P": 1,  # P
            "N": 3,  # N
            "B": 3,  # B
            "R": 5,  # R
            "Q": 9,  # Q
            "K": 100,  # K
            "p": 1,  # P
            "n": 3,  # N
            "b": 3,  # B
            "r": 5,  # R
            "q": 9,  # Q
            "k": 100,  # K
        }
        self.isPieceWhite = {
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
            "k": False,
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
            "k": [+1, -1, +7, -7, +6, -6, +8, -8],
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
            if cell not in self.not_pieces and self.isPieceWhite[cell] == self.isPieceWhite
        )


    def GenerateRawMoves(self, piece, initial_location):
        raw_piece_moves_location = []
        piece_type = self.type[piece]

        if piece_type in ["off", "empty"]:
            return raw_piece_moves_location

        piece_directions = self.directions[piece]

        if piece_type == "pawn":
            front_square = initial_location + piece_directions[1]
            first_diagonal = initial_location + piece_directions[0]
            second_diagonal = initial_location + piece_directions[2]
            if (
                self.board[front_square] in self.not_pieces
            ):  # If the square in front of the pawn is empty
                raw_piece_moves_location.append(initial_location + piece_directions[1])

            attacking_squares = [
                first_diagonal,
                second_diagonal,
            ]  # Squares that the pawn can attack
            attacking_pieces = [
                self.board[square] for square in attacking_squares
            ]  # What is located in those squares?

            for i in range(2):
                if attacking_pieces[i] in self.pieces:
                    if self.isPieceWhite[attacking_pieces[i]] != self.isPieceWhite[piece]:
                        raw_piece_moves_location.append(attacking_squares[i])

        elif piece_type == "knight":
            possible_squares = [
                initial_location + possible_directions
                for possible_directions in piece_directions
            ]
            for square in possible_squares:
                if self.board[square] != "o":  # Not offboard
                    if self.board[square] == "-":  # Free square
                        raw_piece_moves_location.append(square)
                    elif (
                        self.isPieceWhite[self.board[square]] != self.isPieceWhite[piece]
                    ):  # Enemy piece
                        raw_piece_moves_location.append(square)
        elif piece_type == "king":
            possible_squares = [
                initial_location + possible_directions
                for possible_directions in piece_directions
            ]
            for square in possible_squares:
                if self.board[square] != "o":  # Not offboard
                    if self.board[square] == "-":  # Free square
                        raw_piece_moves_location.append(square)
                    elif (
                        self.isPieceWhite[self.board[square]] != self.isPieceWhite[piece]
                    ):  # Enemy piece
                        raw_piece_moves_location.append(square)
        else:
            for direction in piece_directions:
                square = initial_location + direction
                while True:
                    if self.board[square] == "-": ## If it's empty add to possible squares and keep going
                        raw_piece_moves_location.append(square)
                        square += direction
                    elif self.board[square] in self.pieces and self.isPieceWhite[self.board[square]] != self.isPieceWhite[piece]: # If there is a enemy piece add to possible squares and break
                        raw_piece_moves_location.append(square)
                        break
                    else:
                        break
                    
        
        piece_moves_location = [move_location for move_location in raw_piece_moves_location]            
        return piece_moves_location
    
    def GenerateValidMoves(self, piece, initial_location):
        raw_move_squares = self.GenerateRawMoves(piece, initial_location)
        valid_move_squares = []
        for move_square in raw_move_squares:
            move = Move(self, initial_location, move_square)
            if self.isMoveValid(move):
                valid_move_squares.append(move_square)
        return valid_move_squares

    def isMoveValid(self, move):
        self.make_move(move)
        self.white_to_move = not self.white_to_move # Do this to preserve the player turn and prevent checking for the other king
        if self.CheckforChecks(self.white_to_move):            
            self.undo_move()
            self.white_to_move = not self.white_to_move
            return True
        self.undo_move()
        self.white_to_move = not self.white_to_move
        return False
 

    def CheckforChecks(self, isPieceWhite: bool):
        king_index = -1
        if isPieceWhite:
            king = "K"
        else:
            king = "k"
        for i in range(len(self.board)):
            if self.board[i] == king:
                king_index = i

        attacking_pieces = [
            piece for piece in self.pieces if self.isPieceWhite[piece] != isPieceWhite
        ]
        for piece in attacking_pieces:
            if self.type[piece] == 'pawn':
                ray_of_attack = [king_index - self.directions[piece][0], king_index - self.directions[piece][2]]
            else:
                ray_of_attack = self.GenerateValidMoves(piece.swapcase(), king_index)
            for square in ray_of_attack:
                #print(f'square = {GetNotation(square)}')
                #print(f'piece on square {self.board[square]}')
                if self.board[square] == piece:
                    #print("Check!")
                    return True
        return False
    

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
        self.board[last_move.initial_square] = last_move.moved_piece
        self.board[last_move.final_square] = last_move.captured_piece
        self.white_to_move = not self.white_to_move
        return

    def make_move(self, move):
        if (
            move.moved_piece in self.pieces
        ):
            self.board[move.initial_square] = "-"
            self.board[move.final_square] = move.moved_piece
            self.move_log.append(move)
            self.white_to_move = not self.white_to_move  # change sides
            return



class Move:
    def __init__(self, game_state: Chess_gameState, initial_square, final_square):
        self.initial_square = initial_square
        self.final_square = final_square

        self.moved_piece = game_state.board[initial_square]
        self.captured_piece = game_state.board[final_square]

    #def coordinate_to_chess_notation(self):
    #    start_rank = self.start_rank
    #    start_file = column_to_file[self.start_file]
    #    moved_piece_notation = self.moved_piece.upper()





