import cadquery as cq

height = 0.75
diameter = 0.419231
radius = diameter / 2
centers = [(-0.09259, -0.022198), (0.082574, 0.01872)]

result = cq.Workplane('XY')
for pt in centers:
    result = result.moveTo(pt[0], pt[1]).circle(radius)
result = result.extrude(height)
result.val().exportStl('CoV.stl')