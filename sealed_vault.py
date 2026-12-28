# priprityが"right"なら右、違うなら左を優先して向き替えする
# 右優先: 221 Stepでクリア
# 左優先: 105 Stepでクリア
class Direction:
    def __init__(self, d, p):
        self.value = d
        self.priority = p
        self.direction_name = ["north", "east", "south", "west"]

    def get_direction(self):
        return self.value

    def get_direction_name(self):
        return self.direction_name[self.value]

    def turn_right(self):
        self.value += 1
        if self.value >= len(self.direction_name):
            self.value = 0
        print("turn right", self.direction_name[self.value])
        return self.value

    def turn_left(self):
        self.value -= 1
        if self.value < 0:
            self.value = 3
        print("turn left", self.direction_name[self.value])
        return self.value

    def first_turn(self):
        match self.priority:
            case "right":
                self.turn_right()
            case _:
                self.turn_left()

    def second_turn(self):
        match self.priority:
            case "right":
                self.turn_left()
            case _:
                self.turn_right()

    def turn_arround(self):
        if self.value <= 1:
            self.value += 2
        else:
            self.value -= 2
        print("turn arrownd", self.direction_name[self.value])
        return self.value

# 右手を壁につけて進むモード
def touch_wall_move(vault, direction):
    print("壁に手をつけて進むモードで移動中")
    for i in range(4):
        if i == 0:
            direction.turn_right()
        else:
            direction.turn_left()

        res = vault.move(direction.get_direction_name())
        if res.status == "path":
            return res.status
        elif res.status == "wall":
            continue
        else:
            return res.status

    # これで進めれなければ閉じ込められた
    print("閉じ込められました、この場でと留まります")
    print("stop:", pos)
    while True:
        sleep(1.0)

# 通常移動モード
def normal_move(vault, direction, visits):
    for i in range(4):
        # 一歩進む
        res = vault.move(direction.get_direction_name())

        # 移動結果の検証
        if res.status=="wall":
            match i:
                case 0:
                    direction.first_turn()
                    continue
                case 1:
                    direction.turn_arround()
                    continue
                case 2:
                    direction.second_turn()
                    continue
                case 3:
                    print("閉じ込められました、この場でと留まります")
                    print("stop:", pos)
                    while True:
                        sleep(1.0)

        else: return res.status

# Main

direction = Direction(0, "left")
print(direction.get_direction_name())
vault = self.contract.vault
footprint = []
step = 0
touch_wall_mode = False
print("start", vault.position)

while True:
    # 現在地の通過回数を確認
    pos = vault.position
    visits = len(list(filter(lambda x: x.row == pos.row and x.col == pos.col, footprint)))

    # 移動モードを決定
    if visits > 2:
        print("同じ場所を3回目...手を壁につけて進むモードに移行")
        touch_wall_mode = True
    elif touch_wall_mode:
        print("通常モードに戻る")
        touch_wall_mode = False

    # 移動モードを実行
    if touch_wall_mode: status = touch_wall_move(vault, direction)
    else: status = normal_move(vault, direction, visits)

    if status == "exit":
        print("goal", vault.position, "step", step)
        escape = vault.escape()
        if escape.status == "ok":
            transmitter = get_component("transmitter")
            transmitter.connect("earth")
            transmitter.transmit(self.contract.id, escape.key)
        else:
            print(escape.message)
        return

    footprint.append(pos)
    now = vault.position
    print("move:", direction.get_direction_name(), now)
    step += 1
