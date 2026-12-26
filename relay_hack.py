lock = self.contract.lock
code = [0, 0, 0, 0, 0, 0]
for i in range(6):
    for n in range(100):
        code[i] = n
        result = lock.intercept(code)
        print(result)
        if result[i]:
            break
print(code)
transmitter = get_component("transmitter")
transmitter.connect("earth")
transmitter.transmit(self.contract.id, code)