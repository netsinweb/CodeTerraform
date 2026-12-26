# 30 x 30グリッド

tablet = self.contract.tablet
msg = ""
for row in range(tablet.rows):
    for col in range(tablet.cols):
        res = tablet.probe(row, col)
        if res.distance != 0:
            continue

        msg += res.char

print(msg)

trans = get_component("transmitter")
trans.connect("earth")
trans.transmit(self.contract.id, msg)
