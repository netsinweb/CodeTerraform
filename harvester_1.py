class Direction:
    def __init__(self, direction):
        self.val = direction
        self.section = ""
    def string(self):
        return self.val
    def getMoveSection(self, section):
        now_y = section[0]
        now_x = int(section[1:])
        match self.val:
            case "N":
                y = ord(now_y) - 1
                return (chr(y) if y >= 65 else now_y) + str(now_x)
            case "S":
                y = ord(now_y) + 1
                return (chr(y) if y <= 73 else now_y) + str(now_x)
            case "W":
                x = now_x - 1
                return now_y + (str(x) if x >= 1 else str(now_x))
            case "E":
                x = now_x + 1
                return now_y + (str(x) if x <= 24 else str(now_x))

n = Direction("N")
s = Direction("S")
w = Direction("W")
e = Direction("E")

sects = [e,s,s,s,e,e,s,e,s,s,s,w,w,w,n,w,w,n,e,e,n]
scanner = get_component("scanner_1")
scanned = scanner.get_scanned()
pos = self.get_position()
for i in range(sects.length):
    pos = sects[i].getMoveSection(pos)
    if (pos == self.get_position()): continue
    print("Move to " + pos)
    moveres = self.move(pos)
    if moveres.status == "ok":
        if scanned[pos].status != "empty":
            pickupres = self.collect()
            if pickupres.status == "ok":
                if self.get_held() != "":
                    print(pickupres.name + "を" + str(pickupres.value) + "個取得")
                    storedres = self.store()
                    if storedres.status == "ok":
                        print("インベントリへ保管しました")
                        # print(pickupres.name + "を売却")
                        # shop = get_component("shop")
                        # shop.sell(storedres.item_id, 1)
                    else:
                        print("インベントリへの保管ができませんでした: " + storedres.message)
            else:
                print("取得できませんでした: " + pickupres.message)
                break
        else:
            print("この場所は空き地です")
    else:
        print(moveres.message)

    heat = self.get_heat()
    print("現在の熱量: " + str(heat))
print("探索を終了します")
