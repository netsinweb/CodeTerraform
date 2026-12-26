clock = get_component("clock")
while True:
    sunangle = clock.get_elevation()
    panelangle = 90 - sunangle
    self.set_tilt(panelangle)
