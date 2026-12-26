command = "always" # always | all | take | analyze | reagent | extract | send | stat

# 受け取り
def takeSpecimen():
    methodName="標本の受け取り"
    specimen = self.specimen
    if specimen is not None:
        print("チャンバー内に標本が有るため"+methodName+"を中止")
        
    col = get_component("bio_collector_1")
    cargo = col.cargo
    res = self.take_from(col)
    if res.status!="ok":
        print("エラーのため"+methodName+"を中止")
        print(res.message)
        return
    print(cargo.name + "をチャンバー内に受け取り")

# 分析して試薬のレシピを返す
def analyzeSpecimen():
    methodName="分析"
    specimen = self.specimen
    if specimen is None:
        print("チャンバーが空のため"+methodName+"を中止")
        return None
    if specimen.stage!="collected":
        print("標本の準備ができていないため"+methodName+"を中止")
        return None
    
    res = self.analyze()
    if (res.status != "ok"):
        print("実行エラーのため"+methodName+"を中止")
        print(specimen.name + " : " + res.message)
        return
    recipe = res.info.required_recipe
    print(res.info.name + " : " + res.message)
    return recipe

# 試薬の準備
def setReagent(recipe):
    methodName = "試薬の準備"
    specimen = self.specimen
    if specimen is None:
        print("チャンバーが空のため"+methodName+"を中止")
        return None
    if specimen.stage!="analyzed":
        print("分析ができていないため"+methodName+"を中止")
        return None
    
    if recipe == None: recipe = specimen.recipe
    
    inputslot = self.input
    res = inputslot.connect("inventory")
    if res.status != "ok":
        print("インベントリへの接続に失敗したため"+methodName+"を中止")
        print(res.message)
        return

    shop = get_component("shop")
    for reagent in recipe.items():
        # 試薬数の確認
        inv = get_component("inventory")
        shortage = reagent[1] - inv.count(reagent[0]) 
        if shortage > 0:
            # 試薬の数が足りなければ購入
            res = shop.buy(reagent[0], shortage)
            if res.status != "ok":
                print("試薬の購入に失敗したため"+methodName+"を中止")
                print(res.message)
                inputslot.disconnect()
                return

        # 試薬の取り出し
        res = inputslot.take(reagent[0], reagent[1])
        if res.status != "ok":
            print("input slotへの試薬の取り出しに失敗したため"+methodName+"を中止")
            print(res.message)
            inputslot.disconnect()
            return

        # 試薬のセット
        res = self.load(reagent[0], reagent[1])
        if res.status != "ok":
            print("試薬のセットに失敗したため"+methodName+"を中止")
            print(res.message)
            inputslot.disconnect()
            return

        # inputにアイテム残っていれば返却
        qua = inputslot.count()
        if qua == 0: continue
        
        res = inputslot.eject("inventory", reagent[0], qua)
        if res.status != "ok":
            print("input slot内の試薬の返却に失敗したため"+methodName+"を中止")
            print(res.message)
            inputslot.disconnect()
            return
    
    inputslot.disconnect()
    print(methodName+"を完了")

# 抽出
def extractSpecimen(recipe):
    methodName="抽出"
    specimen = self.specimen
    if specimen is None:
        print("チャンバーが空のため"+methodName+"を中止")
        return
    if specimen.stage!="analyzed":
        print("分析ができていないため"+methodName+"を中止")
        return

    # TODO: 正しい試薬がセットされているか確認
    if recipe == None: recipe = specimen.recipe
    reagents = self.loaded_reagents
    for reagent in reagents.items():
        if recipe[reagent[0]] > reagent[1]:
            print("試薬の数が足りないため"+methodName+"を中止")
            print(reagent[0]+"が足りません(必要数:"+str(recipe[reagent[0]])+"/セット数:"+str(reagent[1])+")")
            return
    
    exres = self.extract()
    if exres.status != "ok":
        print("実行エラーのため"+methodName+"を中止")
        print(exres.message)
        return
    print(methodName+"を完了")

# 取り出し
def takeOut():
    methodName="取り出し"
    specimen = self.specimen
    if specimen is not None:
        print("チャンバー内に標本が有るため"+methodName+"を中止")
    
    outputslot = self.output
    outres = outputslot.connect("inventory")
    if outres.status != "ok":
        print("inventoryへの接続に失敗したため"+methodName+"を中止")
        print(outres.message)
        outputslot.disconnect()
        return
    
    stacks = outputslot.stacks()
    if len(stacks)==0:
        print("outputが空のため"+methodName+"を中止")
        outputslot.disconnect()
        return
    
    for stack in stacks:
        res = outputslot.send(stack.id, stack.count)
        if res.status!="ok":
            print("inventoryへの転送に失敗したため"+methodName+"を中止")
            print(res.message)
            outputslot.disconnect()
            return
    
    outputslot.disconnect()
    print(methodName+"を完了")

# Fllow
if command=="stat":
    print("Specimen", self.specimen)
    print("Input", self.input)
    print("Output", self.output)
    print("Loaded reagents", self.loaded_reagents)
    return

recipe=None
if command=="all" or command=="take":
    takeSpecimen()

if command=="all" or command=="analyze":
    recipe = analyzeSpecimen()

if command=="all" or command=="reagent":
    setReagent(recipe)

if command=="all" or command=="extract":
    extractSpecimen(recipe)

if command=="all" or command=="send":
    takeOut()

if command=="always":
    col = get_component("bio_collector_1")
    while True:
        if col.cargo is None:
            sleep(1.0)
            continue
        takeSpecimen()
        recipe = analyzeSpecimen()
        setReagent(recipe)
        extractSpecimen(recipe)
        takeOut()
