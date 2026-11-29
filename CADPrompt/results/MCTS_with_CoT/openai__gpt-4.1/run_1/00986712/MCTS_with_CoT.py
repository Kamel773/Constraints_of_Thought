import cadquery as cq

length = 0.875
width = 0.15
fillet_radius = 0.07
extrude_height = 1.5
hole_diameter = 0.3
hole_radius = hole_diameter / 2
hole_padding = -0.639071

wp = cq.Workplane('XY').rect(length, width).extrude(extrude_height)
# Use a smaller fillet radius to fit geometry, select vertical edges
wp = wp.edges('|Z').fillet(fillet_radius)

hole_y = width / 2
hole_z = extrude_height / 2 + hole_padding / 2
hole_x_left = -length/2 + hole_radius - hole_padding
hole_x_right = length/2 - hole_radius + hole_padding

hole_positions = [
    (hole_x_left, hole_z),
    (hole_x_right, hole_z)
]

result = wp.faces('>Y').workplane(centerOption='CenterOfMass')
result = result.pushPoints([(x, hole_y) for x, z in hole_positions]).hole(hole_diameter)

result.val().exportStl("MCTS_with_CoT.stl")