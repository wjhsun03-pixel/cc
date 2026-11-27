"""행운의 숫자 맞추기 v1 - 표준 라이브러리만 사용하는 콘솔 게임."""
import random

MAX_NUM = 20       # 1부터 이 숫자까지
MAX_TRIES = 5      # 도전 기회


def read_guess(try_no):
    """입력을 검증해서 1~MAX_NUM 사이의 정수만 돌려준다."""
    while True:
        raw = input(f"[{try_no}/{MAX_TRIES}] 1~{MAX_NUM} 숫자 입력: ").strip()
        try:
            guess = int(raw)
        except ValueError:
            print(f"  -> '{raw}' 는 숫자가 아닙니다. 다시 입력하세요.\n")
            continue
        if not 1 <= guess <= MAX_NUM:
            print(f"  -> 1~{MAX_NUM} 사이 숫자만 넣을 수 있습니다.\n")
            continue
        return guess


def play():
    answer = random.randint(1, MAX_NUM)
    print("=" * 44)
    print(f" 행운의 숫자 맞추기 v1 | 1~{MAX_NUM} | 기회 {MAX_TRIES}번")
    print("=" * 44)
    for try_no in range(1, MAX_TRIES + 1):
        guess = read_guess(try_no)
        if guess == answer:
            print(f"\n  정답! {try_no}번 만에 맞혔습니다.")
            return
        hint = "UP   (더 큰 숫자)" if guess < answer else "DOWN (더 작은 숫자)"
        print(f"  -> {hint}\n")
    print(f"\n  기회를 모두 사용했습니다. 정답은 {answer} 였습니다.")


if __name__ == "__main__":
    play()
