import sys

if len(sys.argv) < 2:
    print("사용법: python run.py main.py")
    exit()

script = sys.argv[1]

exec(open(script).read())