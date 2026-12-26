# 
# for i in range(len(scans)):
#     s = scans[i]
#     print(s.name + " : " + s.fragment_id)

#Invebntory内の指定アイテムの個数を返す
def getItemCountFormInventory(item_id):
    inv = get_component("inventory")
    for stack in inv.stacks():
        if stack.id==item_id:
            return stack.count
    return 0

# 注文内容と納品済みのアイテム数、所持アイテム数から採取Planを作成
def makePlan(order):
    plan = list()
    for require in order.requires.items():
        have_count = getItemCountFormInventory(require[0])
        want_count = require[1] - order.delivered[require[0]] - have_count
        if want_count <= 0:
            continue
        plan.append({
            "id": require[0],
            "count": want_count
        })
    if len(plan)==0:
        return None
    return plan

# バイオ取引所の注文設定もしくはコマンド入力があればPlanを返し、無ければ待機
def awaitPlan():
    while True:
        bioex = get_component("bio_exchange_1")
        order = bioex.active_order()
        if order != None:
            plan = makePlan(order)
            if plan != None:
                return plan

        com = self.next_command()
        if (com.status == "ok"):
            plan = list()
            plan.append({
                "id": com.command.args.target,
                "count": com.command.args.num
            })
            return plan
        sleep(1.0)

# 採取ターゲットの取得
def getTarget(item_id):
    scans = self.scan()
    for scan in scans:
        if scan.fragment_id == item_id:
            return scan
    return None

# Flow

while True:
    plans = awaitPlan()

    for plan in plans:
        target = getTarget(plan.id)
        if target == None:
            print("採取ターゲットが見つからないため、採取を中断します。")
            return

        c = 1
        while c <= plan.count:
            if self.cargo != None:
                sleep(1.0)
                continue
            
            collect = self.collect(target.coords)
            if collect.status != "ok":
                print("not collect: " + collect.message)
                continue
                
            print("「" + target.name + "」" + str(c) + "個目を回収しました(残り"+ str(plan.count - c) +"個)")
            c += 1

        print(target.name + "の回収を終えました")
    
    print("回収完了します")
    
