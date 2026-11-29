import cadquery as cq
l = 1.5
w = 0.016304
h = 1.22283
hd = 0.130435
hr = hd / 2
hs = 0.195652
ho = 0.433378
result = cq.Workplane('XY').box(l, h, w, centered=(False, False, False))
hole_centers = [(ho + i * hs) for i in range(3)]
# The error was 'centerOption="Left"' is not a valid option; valid options are "CenterOfMass", "Center", or omitted (defaults to center)
# To place the workplane at the left edge, we can use .workplane(offset=0, origin=(0, 0, 0)) and move the origin as needed,
# or simply use the default center and adjust coordinates accordingly.
# Here, we'll use the default centering and set the Y coordinate to (h/2)
result = result.faces('>Z').workplane()
result = result.pushPoints([(hc, h/2) for hc in hole_centers]).hole(hd, depth=w, clean=True)
result.val().exportStl('CTP.stl')