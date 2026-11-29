import cadquery as cq
length = 0.875
width = 0.15
extrude_height = 1.5
fillet_radius = 0.25
hole_diameter = 0.3
hole_radius = hole_diameter / 2
pad = -0.639071
half_len = length / 2
half_wid = width / 2
wp = cq.Workplane("XY")
# First build the rectangle and extrude it to make a solid
solid = wp.rect(length, width).extrude(extrude_height)
# Now apply fillet to vertical edges (side edges)
solid = solid.edges("|Z").fillet(fillet_radius)
hole_x1 = -half_len + pad
hole_x2 = half_len - pad
hole_y = -half_wid
hole_z = pad
# Place holes on the bottom face
result = solid.faces("<Y").workplane(centerOption="CenterOfMass").pushPoints([(hole_x1, hole_z), (hole_x2, hole_z)]).hole(hole_diameter)
result.val().exportStl("MCTS_with_CoT.stl")