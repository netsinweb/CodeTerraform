# - 設定は基本電力設定のみで1日1回だけ適用となる
# - 効率を100%にするには、その日の熱状態に合った電力に設定する

current_state = ""

while True:
    state = self.thermal_state()
    if current_state == state:
        continue
    current_state = state

    for p in range(11):
        self.set_power(p)
        efficiency = self.efficiency()
        if efficiency<100:
            continue
        print("state:", current_state, "power:", p, "efficiency:", efficiency)
        break
