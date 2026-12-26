command = "all" # all | input | find | deliver | output | order
biome = "frozen"
max_input_slot = 10

# Active Orderの検索
def get_active_order():
    orders = self.orders()
    active_order = dict()
    for order in orders:
        if order.status == "active":
            active_order = order
            break
    return active_order

# オーダーの設定
def set_active_order():
    active_order = get_active_order()
    if active_order==dict():
        print("新たなオーダーを設定します")
        orders = self.orders()
        for order in orders:
            if order.biome == biome and order.status=="available":
                res = self.set_order(order.id)
                if res.status!="ok":
                    print("新たなオーダーの設定に失敗しました")
                    print(res.message)
                    return
                active_order = order
                print(order.name + "を設定しました")
                break

# インベントリ内の確認
def find_inventory():
    active_order = get_active_order()
    for require in active_order.requires.items():
        # サンプル必要数を取得
        need_qua = require[1] - active_order.delivered[require[0]]
        if need_qua == 0: continue
        
        # Inventory内のサンプルの数を取得
        inv = get_component("inventory")
        inv_stacks = inv.stacks()
        inv_qua = int()
        for stack in inv_stacks:
            if stack.id == require[0]:
                inv_qua = stack.count

        #取得できるサンプル数の確認
        if inv_qua==0: return False
        else: return True

# 納品するサンプルの取得
def input_sample():
    active_order = get_active_order()
    for require in active_order.requires.items():
        # サンプル必要数を取得
        need_qua = require[1] - active_order.delivered[require[0]]
        if need_qua == 0: continue
        if need_qua > max_input_slot: need_qua = max_input_slot

        # Inventory内のサンプルの数を取得
        inv = get_component("inventory")
        inv_stacks = inv.stacks()
        inv_qua = int()
        for stack in inv_stacks:
            if stack.id == require[0]:
                inv_qua = stack.count

        #取得できるサンプル数の確認
        if inv_qua==0:
            print(require[0] + "はinventoryにありません")
            continue
        if inv_qua < need_qua:
            need_qua = inv_qua

        res = self.input.connect("inventory")
        if res.status != "ok":
            print("inputからinventoryへの接続に失敗しました")
            print(res.message)
            return
        res = self.input.take(require[0], need_qua)
        if res.status != "ok":
            print("inventoryからinputへの取り出しに失敗しました")
            print(res.message)
            return
        print(require[0] + "を" + str(need_qua) + "個準備...")
    res = self.input.disconnect()
    if res.status != "ok":
        print("inputで接続したinventoryの切断に失敗しました")
        print(res.message)
    print("サンプルの準備が完了しました")

# 納品
def sample_deliver():
    input_sample = self.input.stacks()
    if len(input_sample)==0:
        print("納品できるサンプルが入力されていません")
        return
    for s in input_sample:
        for c in range(s.count):
            res = self.deliver()
            if res.status != "ok":
                print("納品に失敗しました")
                print(res.message)
                return
    print("納品を完了しました")

# output
def sample_output():
    output_stacks = self.output.stacks()
    if len(output_stacks)==0:
        return
    res = self.output.connect("inventory")
    if res.status!="ok":
        print("outputからinventoryへの接続に失敗しました")
        print(res.message)
        return
    for stack in output_stacks:
        res = self.output.send(stack.id, stack.count)
        if res.status!="ok":
            print("outputからinventoryへの転送に失敗しました")
            print(res.message)
            return
    res = self.output.disconnect()
    if res.status!="ok":
        print("outputで接続したinventoryの切断に失敗しました")
        print(res.message)
    print("output内のアイテムをinventoryへ転送しました")

# Fllow

while True:
    if command=="all" or command=="order":
        set_active_order()
    
    if command=="all":
        is_exist = False
        while not is_exist:
            is_exist = find_inventory()
    
    if command=="find":
        is_exist = find_inventory()
        if is_exist: print("サンプルがインベントリ内にあります")
        else: print("サンプルはありません")
    
    if command=="all" or command=="input":
        input_sample()
    
    if command=="all" or command=="deliver":
        sample_deliver()
    
    if command=="all" or command=="output":
        sample_output()
