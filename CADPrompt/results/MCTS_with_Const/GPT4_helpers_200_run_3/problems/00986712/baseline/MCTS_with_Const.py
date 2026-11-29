import cadquery as cq
rect_length = 0.875
rect_width = 0.15
extrude_height = 1.5
fillet_radius = 0.25
hole_diameter = 0.3
hole_radius = hole_diameter / 2.0
pad = -0.639071
# Create and extrude rectangle first
wp = cq.Workplane('XY').rect(rect_length, rect_width).extrude(extrude_height)
# Fillet the two top vertices (Y = +rect_width/2)
base = wp.edges('|Y').fillet(fillet_radius)
x1 = -rect_length/2 + abs(pad)
x2 = rect_length/2 - abs(pad)
y = rect_width/2
# Slight offset to ensure holes are inside the solid
y -= 1e-6
z = extrude_height - abs(pad)
# The face at Y = +rect_width/2 is the '>Y' face; create a workplane on that face
result = base.faces('>Y').workplane(origin=(0,0,0)).pushPoints([(x1, z), (x2, z)]).hole(hole_diameter)
result.val().exportStl("MCTS_with_Const.stl")