import pygame as p
import Chess_Engine 


WIDTH = HEIGHT = 512
DIMENSION = 5
SQ_SIZE = HEIGHT // DIMENSION
MAX_FPS = 15
IMAGES = {}


'''
Initialize a global dictionary of images
'''

def loadImages(gs: Chess_Engine.Chess_gameState):
    pieces = gs.pieces
    for piece in pieces:
        IMAGES[piece] = p.transform.scale(p.image.load("img/" + piece + ".png"), (SQ_SIZE, SQ_SIZE))
    return 


def main():
    p.init()
    screen = p.display.set_mode((WIDTH, HEIGHT), p.RESIZABLE)
    clock = p.time.Clock()
    screen.fill(p.Color("white"))
    gs = Chess_Engine.Chess_gameState()
    loadImages(gs)
    running = True
    sq_selected = () #keep track of the last click of the user, ex: (row, col)
    player_clicks = [] #keep track of player clicks (two tuples: [(3,3), (1,2)])
    while running:
        for e in p.event.get():
            if e.type == p.QUIT:
                running = False
            elif e.type == p.MOUSEBUTTONDOWN:

                location = p.mouse.get_pos()
                c, r = location[0]//SQ_SIZE, location[1]//SQ_SIZE
                sq_selected = (r, c)
                cell_selected = 7*r + c + 15
                piece_selected = gs.board[cell_selected]
                player_clicks.append(sq_selected)
                
            if len(player_clicks) == 2:
                if player_clicks[1] == player_clicks[0]: 
                    player_clicks = []
                else:

                    piece_moves = gs.generate_piece_moves(7*player_clicks[0][0] + player_clicks[0][1] + 15)
                    if (7*player_clicks[1][0] + player_clicks[1][1] + 15) in piece_moves:
                        move = Chess_Engine.Move(gs, player_clicks[0], player_clicks[1])
                        gs.make_move(move)
                        gs.display_board()
                    player_clicks = []

        drawGameState(screen, gs)
        clock.tick(MAX_FPS)
        p.display.flip()                        


def drawGameState(screen, gs: Chess_Engine.Chess_gameState):
    drawBoard(screen)
    #add in piece highlight or move suggestion (later)
    drawPieces(screen, gs)

def drawBoard(screen):
    colors = [p.Color("white"), p.Color("gray")]
    for r in range(DIMENSION):
        for c in range(DIMENSION):
            color = colors[((r+c)%2)]
            p.draw.rect(screen, color, p.Rect(c*SQ_SIZE, r*SQ_SIZE, SQ_SIZE, SQ_SIZE))


def drawPieces(screen, gs: Chess_Engine.Chess_gameState):
    pretty_board = gs.get_pretty_board()
    for r in range(DIMENSION):
        for c in range(DIMENSION):
            piece = pretty_board[r][c]
            if piece != "-" and piece != "o":
                screen.blit(IMAGES[piece], p.Rect(c*SQ_SIZE, r*SQ_SIZE, SQ_SIZE, SQ_SIZE))




if __name__ == "__main__":
    main()