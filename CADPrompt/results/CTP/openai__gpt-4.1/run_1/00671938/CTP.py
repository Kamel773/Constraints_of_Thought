import cadquery as cq

diameter = 0.419231
height = 0.75
radius = diameter / 2
x1, y1 = -0.09259, -0.022198
x2, y2 = 0.082574, 0.01872

# Draw two circles at given coordinates and loft between them
result = (
    cq.Workplane('XY')
    .workplane(offset=0)
    .moveTo(x1, y1).circle(radius)
    .workplane(offset=height)
    .moveTo(x2, y2).circle(radius)
    .loft(combine=True)
)

result.val().exportStl('CTP.stl')