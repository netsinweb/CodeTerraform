atmosphere = get_component("atmosphere")
while True:
    co2 = atmosphere.get_co2()
    inputquantity = co2 / 10
    self.set_intake(inputquantity)
    if (self.waste() >= 55):
        self.dump_waste()
