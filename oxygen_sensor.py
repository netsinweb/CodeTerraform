calibrationfact = 100
oxygensencor = get_component("oxygen_sensor")
oxygen = oxygensencor.get_value()
print(oxygen * calibrationfact)
res = oxygensencor.calibrate(oxygen * calibrationfact)
print(res.status)