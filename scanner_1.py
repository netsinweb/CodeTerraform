for y in range(65, 73):
    for x in range(24):
        sector = chr(y)+str(x+1)
        res = self.scan(sector)
        if (res.status == "ok"):
            print(sector + ": " + res.name)
        else:
            print(sector + ": " + res.message)
