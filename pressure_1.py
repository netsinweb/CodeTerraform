measurement = False
synced = False

low_gauge = self.next_window_low()
high_gauge = self.next_window_high()
print("next", "low:", low_gauge, "high:", high_gauge)

while True:
    gauge = self.gauge()
    if gauge==0 and measurement is False:
        low_gauge = self.next_window_low()
        high_gauge = self.next_window_high()
        measurement = True
        print("next", "low:", low_gauge, "high:", high_gauge)
    if gauge==1:
        measurement = False
        
    if gauge < low_gauge or gauge > high_gauge:
        synced = False
        sleep(1.0)
        continue
    if synced is False and gauge >= low_gauge and gauge <= high_gauge:
        self.sync()
        synced = True
        eff = self.efficiency()
        print("synced", "gauge:", gauge, "efficiency:", eff)
