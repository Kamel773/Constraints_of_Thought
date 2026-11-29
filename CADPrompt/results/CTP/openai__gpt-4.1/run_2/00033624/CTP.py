import cadquery as cq

l = 0.21429
w = 0.75
h = 0.21429
hd = 0.05371
hr = hd / 2
hp = 0.048699

# The 'rect' method does not support the 'center' keyword argument. By default, center=True in CadQuery 2.x
# So we simply remove 'center=True'.

result = (
    cq.Workplane('XY')
    .rect(w, l)  # remove center=True
    .extrude(h, both=True)
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .pushPoints([(-(l/2-hp), 0), (l/2-hp, 0)])
    .hole(hd, h+1)
)

result.val().exportStl('CTP.stl')