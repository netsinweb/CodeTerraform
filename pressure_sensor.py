pressuresencor = get_component("pressure_sensor")
pressure = pressuresencor.get_value()
print(pressure)
if pressure % 2 != 0:
    pressure += 1
res = pressuresencor.stabilize(pressure)
print(res.status)