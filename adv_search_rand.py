import pygame, sys, random, time

CELL = 120
MARGIN = 20
SIZE = CELL * 3 + MARGIN * 2
LINE = 6
pygame.init()
screen = pygame.display.set_mode((SIZE, SIZE))
pygame.display.set_caption("Tic-Tac-Toe (Adversarial Search)")
font = pygame.font.SysFont(None, 36)

# Choose players: "human", "random", or "ai"
PLAYER_X_TYPE = "ai"
PLAYER_O_TYPE = "ai"

class HumanPlayer:
    def get_move(self, board, mark):
        return None

class RandomPlayer:
    def get_move(self, board, mark):
        moves = [i for i,v in enumerate(board) if v==0]
        return random.choice(moves) if moves else -1

class AdversarialPlayer:
    def get_move(self, board, mark):
        best_score = -9999
        best_moves = []
        for i in range(9):
            if board[i] == 0:
                board[i] = mark
                score = self.minimax(board, -mark, False)
                board[i] = 0
                if score > best_score:
                    best_score = score
                    best_moves = [i]
                elif score == best_score:
                    best_moves.append(i)
        # non-random tie-breaking strategy
        return self.tie_break(board, mark, best_moves)

    def tie_break(self, board, mark, moves):
        # Prefer: center -> corners -> edges
        if not moves:
            return -1
        priority = [4, 0, 2, 6, 8, 1, 3, 5, 7]
        for p in priority:
            if p in moves:
                return p
        return moves[0]

    def minimax(self, board, mark, is_max):
        w = check(board)
        if w!=0:
            return w*100
        scores = []
        for i in range(9):
            if board[i] == 0:
                board[i] = mark
                s = self.minimax(board, -mark, not is_max)
                scores.append(s)
                board[i] = 0
        if not scores: return 0
        return max(scores) if is_max else min(scores)

def player_instance(t):
    if t=="human": return HumanPlayer()
    if t=="random": return RandomPlayer()
    if t=="ai": return AdversarialPlayer()

PLAYER_X = player_instance(PLAYER_X_TYPE)
PLAYER_O = player_instance(PLAYER_O_TYPE)

def check(b):
    lines=[(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    for a,b_,c in lines:
        s=b[a]+b[b_]+b[c]
        if s==3:return 1
        if s==-3:return -1
    if all(b):return 2
    return 0

def draw(b):
    screen.fill((240,240,240))
    for i in range(1,3):
        pygame.draw.line(screen,(0,0,0),(MARGIN+i*CELL,MARGIN),(MARGIN+i*CELL,MARGIN+CELL*3),LINE)
        pygame.draw.line(screen,(0,0,0),(MARGIN,MARGIN+i*CELL),(MARGIN+CELL*3,MARGIN+i*CELL),LINE)
    for i,v in enumerate(b):
        r=i//3;c=i%3;x=MARGIN+c*CELL+CELL//2;y=MARGIN+r*CELL+CELL//2
        if v==1:
            o=CELL//2-20
            pygame.draw.line(screen,(0,0,255),(x-o,y-o),(x+o,y+o),LINE)
            pygame.draw.line(screen,(0,0,255),(x-o,y+o),(x+o,y-o),LINE)
        elif v==-1:
            pygame.draw.circle(screen,(255,0,0),(x,y),CELL//2-20,LINE)
    pygame.display.flip()

def pos_to_index(pos):
    x,y=pos
    if not (MARGIN<=x<=MARGIN+CELL*3 and MARGIN<=y<=MARGIN+CELL*3):return None
    c=(x-MARGIN)//CELL;r=(y-MARGIN)//CELL
    return r*3+c

def main():
    b=[0]*9
    mark=1
    w=0
    auto = not (PLAYER_X_TYPE=="human" or PLAYER_O_TYPE=="human")
    draw(b)
    while True:
        if w==0:
            p = PLAYER_X if mark==1 else PLAYER_O
            if auto or not isinstance(p,HumanPlayer):
                m=p.get_move(b,mark)
                if m is not None and b[m]==0:
                    b[m]=mark
                    draw(b)
                    w=check(b)
                    mark*=-1
                    time.sleep(1)
            else:
                for e in pygame.event.get():
                    if e.type==pygame.QUIT: pygame.quit(); sys.exit()
                    if e.type==pygame.MOUSEBUTTONDOWN:
                        m=pos_to_index(e.pos)
                        if m is not None and b[m]==0:
                            b[m]=mark
                            draw(b)
                            w=check(b)
                            mark*=-1
            if not auto:
                pygame.event.pump()
        else:
            text = "Draw!" if w==2 else ("X Wins!" if w==1 else "O Wins!")
            t=font.render(text,True,(0,0,0))
            screen.blit(t,(SIZE//2-60,SIZE//2-20))
            pygame.display.flip()
            for e in pygame.event.get():
                if e.type==pygame.QUIT: pygame.quit(); sys.exit()

main()

