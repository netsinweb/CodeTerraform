c = self.contract
earthstr = ",".join(sorted(c.earth_ref))
samples = sorted(c.samples)
alien_list = []
for i in range(len(samples)):
    if earthstr.find(samples[i]) == -1:
        alien_list.append(samples[i])
        print("#" + str(i) + ": hit")
    else:
        print("#" + str(i) + "...")
print(str(len(alien_list)) + "個のサンプルを発見")

transmitter = get_component("transmitter")
transmitter.connect("earth")
transmitter.transmit(c.id, alien_list)
