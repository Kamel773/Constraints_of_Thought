import cadquery as cq

length = 0.875
width = 0.15
height = 1.5
fillet_r = 0.25
hole_d = 0.3
pad = 0.063

wp = cq.Workplane('XY')
# First create the rectangle and extrude to make a solid
rect = wp.rect(length, width)
solid = rect.extrude(height)
# Fillet only vertical edges parallel to Z (side edges)
solid = solid.edges('|Z').fillet(fillet_r)

x1 = length/2 - pad
x2 = -length/2 + pad
y = -width/2 + pad

holes = (solid.faces('>Z')
              .workplane(centerOption='CenterOfBoundBox')
              .pushPoints([(x1, y), (x2, y)])
              .hole(hole_d))

result = holes
result.val().exportStl('CoV.stl')