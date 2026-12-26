# パスコード15桁(各桁1～5)

terminal = self.contract.terminal
code=[1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]
res = terminal.guess(code)

def check_num(code, idx, res):
    for n in range(4):
        code[idx] = n + 2
        current_res = terminal.guess(code)
        if current_res.correct < res.correct:
            code[idx] = 1
            return
        if current_res.correct > res.correct:
            res.correct = current_res.correct
            return

for idx in range(terminal.length):
    check_num(code, idx, res)

print(code)

trans = get_component("transmitter")
trans.connect("earth")
trans.transmit(self.contract.id, code)
