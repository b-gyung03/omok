from omok_utils import *

# board = make_board()
# print(len(board), len(board[0]))
# print(in_board(0, 0), in_board(15, 0), in_board(3, -1))

# from omok_utils import *

# board = make_board()
# for c in [3, 4, 5, 6] :                    # 가로로 흑4개 : (7,3) ~ (7,6)
#     board[7][c] = BLACK

# print(can_place(board, 7, 7), can_place(board, 7, 5))   # 블록3
# print(can_place(board, 15, 0))            # 블록3 : 판밖
# print(count_dir(board, 7, 3, 0, 1))       # 블록4 : (7,3)에서 → 방향
# print(count_dir(board, 7, 6, 0, -1))      # 블록4 : (7,6)에서 ← 방향
# print(count_dir(board, 7, 3, 1, 0))       # 블록4 : (7,3)에서 ↓ 방향
# print(is_win(board, 7, 6))                # 블록5 : 4개→ 아직

# board[7][7] = BLACK                       # 하나더두면
# print(is_win(board, 7, 7))                # 블록5 : 5개 → 승리

# board = make_board()                      # 대각선 ╲ 확인용 새판

# for i in range(5) :
#     board[i][i] = WHITE                   # (0,0) (1,1) … (4,4)
# print(is_win(board, 2, 2))                # 가운데 돌로 판정해도 승리

# board = make_board()                       # 3-3 확인용 새판
# board[5][6] = BLACK                        # ─ 가로 2개
# board[5][7] = BLACK
# board[3][8] = BLACK                        # │ 세로 2개
# board[4][8] = BLACK
# board[5][8] = BLACK                        # 교차점에 두기
# print(is_open_three(board, 5, 8, 0, 1))    # 가로
# print(is_open_three(board, 5, 8, 1, 0))    # 세로
# print(is_double_three(board, 5, 8))
# board[5][5] = WHITE                        # 가로 왼쪽 끝을 막으면
# print(is_double_three(board, 5, 8))

# board = make_board()
# print(is_full(board))                     # 블록8 : 빈판→ False
# full = make_board()

# for r in range(SIZE) :
#     for c in range(SIZE) :
#         full[r][c] = BLACK                # 확인용: 모든 칸을 흑으로

# print(is_full(full))                      # 블록8 : 꽉찬판 → True
# print(next_turn(BLACK), next_turn(WHITE)) # 블록9
# board[5][5] = WHITE
# board[5][6] = BLACK
# text = board_text(board)                  # 블록10
# lines = text.split('\n')                  # 여러 줄 글자 → 줄목록
# print(len(lines))                         # 머리 글 1줄 + 15줄
# print(lines[0])                           # 열번 호줄
# print(lines[6])                           # 5행

# board = make_board()                                 # 블록1
# print(len(board), len(board[0]))
# print(in_board(0, 0), in_board(15, 0), in_board(3, -1))  # 블록2

# for c in[3, 4, 5, 6]:                               # 가로로흑4개
#     board[7][c] = BLACK

# print(can_place(board, 7, 7), can_place(board, 7, 5))    # 블록3
# print(count_dir(board, 7, 3, 0, 1))                  # 블록4 : → 3개
# print(is_win(board, 7, 6))                           # 블록5 : 4개 → False
# board[7][7] = BLACK
# print(is_win(board, 7, 7))                           # 블록5 : 5개 → True

# board = make_board()                                 # 3-3 확인용 새판
# board[5][6] = BLACK                                  # ─ 가로 2개
# board[5][7] = BLACK
# board[3][8] = BLACK                                  # │ 세로 2개
# board[4][8] = BLACK
# board[5][8] = BLACK                                  # 교차점에 두기
# print(is_open_three(board, 5, 8, 0, 1))              # 블록6 : 가로 열린 3
# print(is_open_three(board, 5, 8, 1, 0))              # 블록6 : 세로 열린 3
# print(is_double_three(board, 5, 8))                  # 블록7 : 3-3 → True
# board[5][5] = WHITE                                  # 가로 한 쪽 끝을 막으면
# print(is_double_three(board, 5, 8))                  # 블록7 : False
# print(is_full(board), next_turn(BLACK), next_turn(WHITE))  # 블록8 · 9
# print(board_text(board).split('\n')[6])              # 블록10 : 5행만

# 심화 A
# board = make_board()
# for c in range(2, 8):
#     board[7][c] = BLACK                                  # (7,2)~(7,7) 흑 6개
# print(is_win(board, 7, 7), is_overline(board, 7, 7))     # False True  (흑 6개 : 승리 아님 · 장목)
# board[7][2] = EMPTY                                      # 하나 빼면 5개
# print(is_win(board, 7, 7), is_overline(board, 7, 7))     # True False  (흑 정확히 5개 : 승리)
# for c in range(2, 8):
#     board[7][c] = WHITE                                  # 같은 6개를 백으로
# print(is_win(board, 7, 7))                               # True        (백 6개 : 승리)

# 심화 B
print('--- 심화 B ---')
board = make_board()
for r, c in [(5, 6), (5, 7), (3, 8), (4, 8)]:
    board[r][c] = BLACK
print(is_forbidden(board, 5, 8, BLACK))                  # True   (3-3 자리)
print(board[5][8])                                       # ·      (빈 칸으로 되돌려짐)
print(is_forbidden(board, 5, 9, BLACK))                  # False  (다른 자리)
print(is_forbidden(board, 5, 8, WHITE))                  # False  (백은 금지 없음)
board = make_board()
for c in [2, 3, 4, 6, 7]:
    board[7][c] = BLACK
print(is_forbidden(board, 7, 5, BLACK))                  # True   (6목이 되는 장목 자리)