thermometer = get_component("thermometer")
thermo = thermometer.get_value()
print(thermo)
transmitter = get_component("transmitter")
res = transmitter.connect("earth")
print(res)
if res.status == "ok":
    sendres = transmitter.transmit("current_temperature", thermo)
    print(sendres)
