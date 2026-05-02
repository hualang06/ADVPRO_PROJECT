import os
import pickle
from dataclasses import dataclass, field

class Place:
    def __init__(self, name, buy=None, sell=None, event=None):
        self.name = name
        self.buy = buy or {}
        self.sell = sell or {}
        self.event = event


''' 기록용 '''
class GameLogger:
    def __init__(self):
        self.output_no = 1
        self.input_no = 1
        self.output_file = open("game_output.txt", "w", encoding="utf-8")
        self.input_file = open("player_input.txt", "w", encoding="utf-8")
        self.all_inputs = []

    def say(self, text=""):
        print(text)
        self.output_file.write(f"[{self.output_no}] {text}\n")
        self.output_no += 1

    def ask(self, prompt="입력: "):
        value = input(prompt).strip()
        self.all_inputs.append(value)
        self.input_file.write(f"[{self.input_no}] 입력: {value}\n")
        self.output_file.write(f"[{self.output_no}] 입력: {value}\n")
        self.input_no += 1
        self.output_no += 1
        return value

    def close(self):
        self.output_file.close()
        self.input_file.close()


logger = GameLogger()

def make_default_event_file():
  data = {
    'events': {
        '중앙도서관': '자리에 짐을 잔뜩 올려서 차지하고,\n키오스크에서 배석받은 학생이 와도 비켜주지 않는 빌런이 있다.',
        '공터2': '학생회관에서 버린 음식물쓰레기가 부패하여 학생회관으로 흘러들어가고 있다!'
    },
    'quests': {
        '교내 부조리 수사': {
          'description': '교내 어딘가에서 부조리가 일어나고있다. 본관에 보고하라.',
          'answer': '중앙도서관',
          'report': '본관'
        },
        '교내 위생사건 수사': {
          'description': '식중독 원인을 찾아 세브란스에 보고하라.',
          'answer': '공터2',
          'report': '세브란스'
        }
    }
  }
  with open('events.pkl', 'wb') as f:
    pickle.dump(data, f)
  
def load_event_data():
    if not os.path.exists('events.pkl'):
      make_default_event_file()
    with open('events.pkl', 'rb') as f:
      return pickle.load(f)  

    if 'events' not in data or 'quests' not in data:
      make_default_event_file()
      with open('events.pkl', 'rb') as f:
          data = pickle.load(f)

    return data 
       
event_data = load_event_data()
event_infos = event_data['events']
quest_data = event_data['quests']

''' 데이터 클래스 '''
class Quest:
  def __init__(self, name, description, report_place):
     self.name = name
     self.description = description
     self.report_place = report_place
     self.completed = False

''' 지도 '''
grid = [
  ["종합관","본관","경영관","노천극장","새천년관","이윤재관"],
  ["백양관","백양로5","대강당","음악관","알렌관","ABMRC"],
  ["중앙도서관","독수리상","학생회관","루스채플","재활병원","치과대학"],
  ["체육관","백양로3","공터2","광혜원","어린이병원","세브란스"],
  ["공학관","백양로2","백주년기념관","안과병원","제중관",None],
  ["공학원","백양로1","공터1","암병원","의과대학",None],
  ["연대앞 버스정류장","정문","스타벅스","세브란스버스정류장",None,None]
]

game_map = {}

for i in range(len(grid)):
    for j in range(len(grid[0])):
      if grid[i][j] is None:
              continue

      place = grid[i][j]
      game_map[place] = {}

      # 동
      if j+1 < len(grid[0]) and grid[i][j+1]:
        game_map[place]["동"] = grid[i][j+1]
      # 서
      if j-1 >= 0 and grid[i][j-1]:
        game_map[place]["서"] = grid[i][j-1]
      # 북
      if i-1 >= 0 and grid[i-1][j]:
        game_map[place]["북"] = grid[i-1][j]
      # 남
      if i+1 < len(grid) and grid[i+1][j]:
        game_map[place]["남"] = grid[i+1][j]

''' 장소별 아이템 '''
place_items = {
    # 구매 (5000, 3000)
    '학생회관' : {
       'buy' : {
          '두쫀쿠' : (5000, 10), 
          '카페라떼' : (3000, 5)}
          },

    # 구매 (4000, 2000)
    '스타벅스' : {
       'buy' : {'두쫀쿠' : (4000, 10), 
                '카페라떼' : (2000, 5)}
          },
    'ABMRC' : {
       'buy' : {'두쫀쿠' : (4000, 10), 
                '카페라떼' : (2000, 5)}
          },

    # 판매 (7000, 4000)
    '체육관' : {'sell' : {'두쫀쿠' : 7000, '카페라떼' : 4000}},
    '공학관' : {'sell' : {'두쫀쿠' : 7000, '카페라떼' : 4000}},
    '공학원' : {'sell' : {'두쫀쿠' : 7000, '카페라떼' : 4000}},
    '재활병원' : {'sell' : {'두쫀쿠' : 7000, '카페라떼' : 4000}},
    '어린이병원' : {'sell' : {'두쫀쿠' : 7000, '카페라떼' : 4000}},
    '종합관' : {'sell' : {'두쫀쿠' : 7000, '카페라떼' : 4000}},
    '체육관' : {'sell' : {'두쫀쿠' : 7000, '카페라떼' : 4000}},
    '노천극장' : {'sell' : {'두쫀쿠' : 7000, '카페라떼' : 4000}},

    # 판매 (6000, 3000)
    '중앙도서관' : {'sell' : {'두쫀쿠' : 6000, '카페라떼' : 3000}},
    '백양관' : {'sell' : {'두쫀쿠' : 6000, '카페라떼' : 3000}},
    '대강당' : {'sell' : {'두쫀쿠' : 6000, '카페라떼' : 3000}},
    '백주년기념관' : {'sell' : {'두쫀쿠' : 6000, '카페라떼' : 3000}},
    '안과병원' : {'sell' : {'두쫀쿠' : 6000, '카페라떼' : 3000}},
    '암병원' : {'sell' : {'두쫀쿠' : 6000, '카페라떼' : 3000}},
    '새천년관' : {'sell' : {'두쫀쿠' : 6000, '카페라떼' : 3000}},
    '알렌관' : {'sell' : {'두쫀쿠' : 6000, '카페라떼' : 3000}},
    '제중관' : {'sell' : {'두쫀쿠' : 6000, '카페라떼' : 3000}},
    '의과대학' : {'sell' : {'두쫀쿠' : 6000, '카페라떼' : 3000}},
    '치과대학' : {'sell' : {'두쫀쿠' : 6000, '카페라떼' : 3000}},
    '세브란스' : {'sell' : {'두쫀쿠' : 6000, '카페라떼' : 3000}},
    '본관' : {'sell' : {'두쫀쿠' : 6000, '카페라떼' : 3000}},
    '경영관' : {'sell' : {'두쫀쿠' : 6000, '카페라떼' : 3000}},
  }

places = {}

for place in game_map.keys():
    buy = place_items.get(place, {}).get("buy")
    sell = place_items.get(place, {}).get("sell")
    event = event_infos.get(place)

    places[place] = Place(place, buy, sell, event)

class Player:
  def __init__(self):
    self.hp = 10
    self.money = 10000
    self.location = '연대앞 버스정류장'
    self.inventory = {}
    self.difficulty = '보통'

    self.quests = []            # 현재 진행 중 임무 목록
    self.completed_quests = []  # 완료된 임무 목록
    self.need_go_eagle = False  # 정문 -> 독수리상 이동 유도 플래그
    self.move_count = 0

  def hp_loss(self):
    return 2 if self.difficulty == '어려움' else 1

  ''' 기능 '''  
  def move(self, d):
    if d not in game_map[self.location]:
        logger.say('그 방향은 막혔어.')
        return

    self.location = game_map[self.location][d]

    # HP 감소
    self.hp -= self.hp_loss()
    self.hp = max(0, self.hp)

    if self.hp == 0:
        logger.say("HP가 0이 되었다... 쓰러졌다.")
        return "dead"

    place_obj = places[self.location]

    msg = f"{self.location}에 도착했다."

    if place_obj.event:
        msg += f" {place_obj.event}"

    tags = []

    if place_obj.buy:
        tags.append("구매")
    if place_obj.sell:
        tags.append("판매")

    if self.location in ["정문", "독수리상", "본관", "세브란스", "이윤재관"]:
        tags.append("임무")

    if self.location == "독수리상":
        if "판매" not in tags:
            tags.append("판매")

    if tags:
        msg += " [" + ", ".join(tags) + "]"

    logger.say(msg)

  def show_status(self):
    logger.say(f'계좌의 잔액 = {self.money}원')
    logger.say(f'HP = {self.hp}')
    logger.say(f'현재위치 = {self.location}')

    dirs = []
    for d in ['동', '서', '남', '북']:
       dirs.append(game_map[self.location].get(d, '막힘'))
    
    logger.say("동서남북 = " + ", ".join(dirs)) 

  def quest_action(self):
    if self.location == "정문":
        if not self.need_go_eagle:
            logger.say("학교에서 어떤 일들이 일어나고있는지 소식들이 모이는 독수리상에서 알아보자.")
            self.need_go_eagle = True
            logger.say("[임무목록]에 임무가 추가되었습니다.")
        else:
            logger.say("이미 독수리상에 가라는 임무를 받았습니다.")

    elif self.location == "독수리상":
        if self.need_go_eagle:
            logger.say("다음의 임무가 해결되었다! [학교에서 어떤 일들이 일어나고있는지 소식들이 모이는 독수리상에서 알아보자.]")

            for name, q in quest_data.items():
                already_have = any(quest.name == name for quest in self.quests)
                already_done = name in self.completed_quests

                if not already_have and not already_done:
                    self.quests.append(
                        Quest(name, q["description"], q["report"])
                    )

            for q in self.quests:
                logger.say(f"{q.name} - {q.description}")

            self.need_go_eagle = False
        else:
            logger.say("정문에서 받은 임무가 없어서 해결할 대상이 없습니다.")

    elif self.location == "본관":
        quest_name = "교내 부조리 수사"

        if not any(q.name == quest_name for q in self.quests):
            logger.say("보고할 부조리 수사 임무가 없습니다.")
            return

        logger.say("교내 어디에 부조리가 있나?")
        ans = logger.ask()

        if ans == quest_data[quest_name]["answer"]:
            logger.say(f"다음의 임무가 해결되었다! [{quest_name}]")
            self.completed_quests.append(quest_name)
            self.quests = [q for q in self.quests if q.name != quest_name]
            logger.say("수업들으러 이윤재관 가야지!")
        else:
            logger.say("아직 정확한 장소를 찾지 못했다.")

    elif self.location == "세브란스":
        quest_name = "교내 위생사건 수사"

        if not any(q.name == quest_name for q in self.quests):
            logger.say("보고할 위생사건 수사 임무가 없습니다.")
            return

        logger.say("교내 어디에 식중독 원인이 있나?")
        ans = logger.ask()

        if ans == quest_data[quest_name]["answer"]:
            logger.say(f"다음의 임무가 해결되었다! [{quest_name}]")
            self.completed_quests.append(quest_name)
            self.quests = [q for q in self.quests if q.name != quest_name]
            logger.say("수업들으러 이윤재관 가야지!")
        else:
            logger.say("아직 정확한 장소를 찾지 못했다.")

    elif self.location == "이윤재관":
        abuse_done = "교내 부조리 수사" in self.completed_quests
        food_done = "교내 위생사건 수사" in self.completed_quests

        if abuse_done and food_done:
            logger.say("부조리와 식중독 수사를 완료했구나! 수업은 이걸로 끝입니다. 또 만나요~")
            return "end"
        elif abuse_done:
            logger.say("부조리 수사를 완료했구나! 식중독 원인도 찾아주세요~")
        elif food_done:
            logger.say("식중독 수사를 완료했구나! 부조리도 찾아주세요~")
        else:
            logger.say("아직 해결한 임무가 없습니다.")

    else:
        logger.say("여기서는 임무를 수행할 수 없습니다.")

  def bag(self):
    if not self.inventory:
        logger.say("가방이 비어있습니다.")
        return

    items_str = ", ".join([f"{k} x{v}" for k, v in self.inventory.items()])
    logger.say(f"가방을 엽니다 [{items_str}]")

    item = logger.ask()

    if item not in self.inventory:
        logger.say("없는 아이템")
        return

    if item == "두쫀쿠":
        self.hp += 10
        logger.say(f"{item}를 먹었습니다. HP={self.hp}")
    elif item == "카페라떼":
        self.hp += 5
        logger.say(f"{item}를 마셨습니다. HP={self.hp}")

    self.inventory[item] -= 1

    if self.inventory[item] == 0:
        del self.inventory[item]

  def buy(self):
    place_obj = places[self.location]

    if not place_obj.buy:
        logger.say("구매 불가")
        return

    items = list(place_obj.buy.items())

    for i, (name, (price, hp)) in enumerate(items, 1):
        logger.say(f"{i}) {name}: {price}원, HP가 {hp}만큼 증가한다.")
    logger.say(f"{len(items)+1}) 종료")

    while True:
        c = logger.ask()

        if c == str(len(items)+1):
            logger.say("구매를 종료합니다.")
            break

        if not c.isdigit() or int(c) < 1 or int(c) > len(items):
            logger.say("잘못된 선택")
            continue

        name, (price, hp) = items[int(c)-1]

        if self.money < price:
            logger.say(f"{name} 구매 실패 (잔액 부족)")
            continue

        self.money -= price
        self.inventory[name] = self.inventory.get(name, 0) + 1

        logger.say(f"{name}를 구매했다. 잔액 = {self.money}")

  def sell(self):
    place_obj = places[self.location]

    if not place_obj.sell:
        logger.say("판매 불가")
        return

    while True:
        items = [name for name in self.inventory if name in place_obj.sell]

        if not items:
            logger.say("팔 것이 없어서 종료합니다.")
            return

        logger.say("무엇을 판매하시겠습니까?")
        for i, name in enumerate(items, 1):
            logger.say(f"{i}) {name} x{self.inventory[name]}")
        logger.say(f"{len(items)+1}) 종료")

        c = logger.ask()

        if c == str(len(items)+1):
            logger.say("판매를 종료합니다.")
            break

        if not c.isdigit() or int(c) < 1 or int(c) > len(items):
            logger.say("잘못된 선택")
            continue

        name = items[int(c)-1]
        price = place_obj.sell[name]

        self.money += price
        self.inventory[name] -= 1

        if self.inventory[name] == 0:
            del self.inventory[name]

        logger.say(f"{name}를 판매해서 {price}원을 벌었다. 잔액 = {self.money}원")

  def show_quest_list(self):
    if not self.quests:
        logger.say("현재 진행 중인 임무가 없습니다.")
        return

    logger.say("확인할 임무를 선택하세요:")

    for i, q in enumerate(self.quests, 1):
        logger.say(f"{i}) {q.name}")

    choice = logger.ask()

    if not choice.isdigit() or int(choice) < 1 or int(choice) > len(self.quests):
        logger.say("잘못된 선택")
        return

    selected = self.quests[int(choice)-1]
    logger.say(f"{selected.name} - {selected.description}")

  def set_diff(self):
    logger.say("1) 보통")
    logger.say("2) 어려움")
    c = logger.ask().strip()

    if c == "2" or c == "어려움":
        self.difficulty = "어려움"
    else:
        self.difficulty = "보통"

  def save(self):
    data = {
        "hp": self.hp,
        "money": self.money,
        "location": self.location,
        "inventory": self.inventory,
        "quests": [(q.name, q.description, q.report_place) for q in self.quests],
        "completed": self.completed_quests,
        "difficulty": self.difficulty,
        "inputs": logger.all_inputs
    }

    filename = "save.pkl"

    with open(filename, "wb") as f:
        pickle.dump(data, f)

    logger.say(f"{filename} 파일에 저장되었습니다.")
  
  def load(self):
    files = [f for f in os.listdir() if f.endswith(".pkl") and f != "events.pkl"]

    if not files:
        logger.say("불러올 파일이 없습니다.")
        return

    logger.say("불러올 파일을 선택하세요:")
    for i, f in enumerate(files, 1):
        logger.say(f"{i}) {f}")

    choice = logger.ask()

    if choice.isdigit():
        idx = int(choice) - 1
        if idx < 0 or idx >= len(files):
            logger.say("잘못된 선택")
            return
        filename = files[idx]
    else:
        filename = choice  # 직접 입력

    with open(filename, "rb") as f:
        data = pickle.load(f)

    self.hp = data["hp"]
    self.money = data["money"]
    self.location = data["location"]
    self.inventory = data["inventory"]
    self.completed_quests = data["completed"]
    self.difficulty = data["difficulty"]

    # quests 복원
    self.quests = []
    for name, desc, report in data["quests"]:
        self.quests.append(Quest(name, desc, report))

    logger.say("불러오기 완료!")
    logger.all_inputs = data["inputs"]

def main():
    p = Player()

    logger.say('송도 생활을 마치고 신촌에 처음 도착했다.\n연대앞 버스정류장이다.')
    p.set_diff()

    while True:
        cmd = logger.ask()

        if cmd in ['동', '서', '남', '북']:
            result = p.move(cmd)

            if result == "dead":
                logger.say("게임 오버")
                logger.say("다시 시작하려면 프로그램을 재실행하세요.")
                break
        elif cmd == '상태':
            p.show_status()

        elif cmd == '가방':
            p.bag()

        elif cmd == '구매':
            p.buy()

        elif cmd == '판매':
            p.sell()

        elif cmd == '저장':
            p.save()

        elif cmd == '불러오기':
            p.load()

        elif cmd == "임무":
            result = p.quest_action()

            if result == "end":
                break

        elif cmd == "임무목록":
            p.show_quest_list()

        elif cmd == '종료':
            break

        else:
            logger.say('잘못된 입력')

    logger.close()


if __name__ == '__main__':
    main()