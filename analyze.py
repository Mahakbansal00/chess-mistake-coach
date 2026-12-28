import chess
import chess.engine
import chess.pgn
import sys

BLUNDER = 300
MISTAKE = 150
INACCURACY = 70

def analyze(pgn_path):
    engine = chess.engine.SimpleEngine.popen_uci("stockfish")
    with open(pgn_path) as f:
        game = chess.pgn.read_game(f)

    board = game.board()
    prev_score = None

    for move in game.mainline_moves():
        mover = board.turn
        san = board.san(move)
        move_no = board.fullmove_number

        board.push(move)
        info = engine.analyse(board, chess.engine.Limit(depth=12))
        score = info["score"].white().score(mate_score=10000)

        if prev_score is not None:
            loss = (prev_score - score) if mover == chess.WHITE else (score - prev_score)
            if loss >= BLUNDER:
                tag = "BLUNDER"
            elif loss >= MISTAKE:
                tag = "Mistake"
            elif loss >= INACCURACY:
                tag = "Inaccuracy"
            else:
                tag = None
            if tag:
                side = "White" if mover == chess.WHITE else "Black"
                print(f"Move {move_no} ({side}): {san} -> {tag} (lost {loss} cp)")

        prev_score = score

    engine.quit()

if __name__ == "__main__":
    analyze(sys.argv[1])