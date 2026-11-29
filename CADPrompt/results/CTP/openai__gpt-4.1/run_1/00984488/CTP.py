import cadquery as cq

w = 0.86802
h = 0.86802
d = 0.86802
extrude_h = 0.152284
y_top = h / 2

# Create the rectangle base
profile = (
    cq.Workplane('XY')
    .moveTo(-w/2, -h/2)
    .lineTo(w/2, -h/2)
    .lineTo(w/2, y_top)
    .threePointArc((0, y_top + d/2), (-w/2, y_top))
    .lineTo(-w/2, -h/2)
    .close()
)

result = profile.extrude(extrude_h)
result.val().exportStl('CTP.stl')