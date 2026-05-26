import pygame as p
import Chess_Engine
import math


WIDTH = HEIGHT = 512
DIMENSION = 5
SQ_SIZE = HEIGHT // DIMENSION
MAX_FPS = 15
IMAGES = {}


"""
Initialize a global dictionary of images
"""


def loadImages(gs: Chess_Engine.Chess_gameState):
    pieces = gs.pieces
    for piece in pieces:
        IMAGES[piece] = p.transform.scale(
            p.image.load("img/" + piece + ".png"), (SQ_SIZE, SQ_SIZE)
        )
    return


def draw_spherical_shell(surface, center_x, center_y, radius, color):
    """Draw a filled ring (spherical shell) inside a square"""
    outer_radius = radius
    inner_radius = radius // 2
    
    # Draw outer filled circle
    p.draw.circle(surface, color, (center_x, center_y), outer_radius)
    
    # Draw inner circle with white to create the ring
    p.draw.circle(surface, p.Color("white"), (center_x, center_y), inner_radius)


def main():
    p.init()
    screen = p.display.set_mode((WIDTH, HEIGHT), p.RESIZABLE)
    clock = p.time.Clock()
    screen.fill(p.Color("white"))
    gs = Chess_Engine.Chess_gameState()
    loadImages(gs)
    running = True
    sq_selected = ()  # keep track of the last click of the user, ex: (file, col)
    player_clicks = []  # keep track of player clicks (two tuples: [(3,3), (1,2)])
    while running:
        for e in p.event.get():
            if e.type == p.QUIT:
                running = False
            elif e.type == p.MOUSEBUTTONDOWN:
                
                location = p.mouse.get_pos()
                c, r = location[0] // SQ_SIZE, location[1] // SQ_SIZE
                cell_selected = 7 * r + c + 15
                piece_selected = gs.board[cell_selected]
                player_clicks.append(cell_selected)
                


            if len(player_clicks) == 2:
                
                if player_clicks[1] == player_clicks[0]:
                    player_clicks = []
                
                else:
                    piece_location = player_clicks[0]
                    target_location = player_clicks[1]
                    moved_piece = gs.board[piece_location]

                    piece_moves = gs.GenerateValidMoves(
                        piece=moved_piece, initial_location=piece_location
                    )

                    if target_location in piece_moves and gs.isPieceWhite[moved_piece] == gs.white_to_move:
                        side = gs.white_to_move
                        move = Chess_Engine.Move(gs, piece_location, target_location)
                        gs.make_move(move)
                        gs.display_board()
                        if gs.CheckforChecks(side):
                            print("In Check >:(")
                        else:
                            print("Not in Check :)")
                        print()
                        print()
                        if gs.white_to_move:
                            print("White Turn")
                        else:
                            print("Black Turn")
                    player_clicks = []

        drawGameState(screen, gs, player_clicks)
        clock.tick(MAX_FPS)
        p.display.flip()

def drawPossibleMoves(screen, gs: Chess_Engine.Chess_gameState, piece_location):
    piece = gs.board[piece_location]
    possible_squares = gs.GenerateValidMoves(piece, piece_location)
    for square in possible_squares:
        captured_piece = gs.board[square]
        x, y = Chess_Engine.IndextoRankFile(square)
        print(f'square = {square}')
        print(f'x, y = {(x, y)}')
        center_x = (x - 1) * SQ_SIZE + SQ_SIZE / 2
        center_y = (y - 1) * SQ_SIZE + SQ_SIZE / 2
        if captured_piece not in ('o', '-'):
            p.draw.circle(screen, p.Color("green"), (center_x, center_y), SQ_SIZE//6)
        else:
            draw_spherical_shell(screen, center_x, center_y, SQ_SIZE // 5, p.Color("green"))



def drawGameState(screen, gs: Chess_Engine.Chess_gameState, player_clicks):
    drawBoard(screen)
    drawPieces(screen, gs)
    if len(player_clicks) == 1:
        cell_selected = player_clicks[0]
        piece_selected = gs.board[cell_selected]
        if piece_selected not in gs.not_pieces:
            if gs.isPieceWhite[piece_selected] == gs.white_to_move: # E.g. if the player selects a white piece in white turn
                drawPossibleMoves(screen, gs, cell_selected)


def drawBoard(screen):
    colors = [p.Color("white"), p.Color("gray")]
    for r in range(DIMENSION):
        for c in range(DIMENSION):
            color = colors[((r + c) % 2)]
            p.draw.rect(
                screen, color, p.Rect(c * SQ_SIZE, r * SQ_SIZE, SQ_SIZE, SQ_SIZE)
            )


def drawPieces(screen, gs: Chess_Engine.Chess_gameState):
    pretty_board = gs.get_pretty_board()
    for r in range(DIMENSION):
        for c in range(DIMENSION):
            piece = pretty_board[r][c]
            if piece != "-" and piece != "o":
                screen.blit(
                    IMAGES[piece], p.Rect(c * SQ_SIZE, r * SQ_SIZE, SQ_SIZE, SQ_SIZE)
                )
                # Draw spherical shell inside the square




if __name__ == "__main__":
    main()
