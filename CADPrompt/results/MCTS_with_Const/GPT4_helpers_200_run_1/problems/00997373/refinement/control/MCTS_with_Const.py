import cadquery as cq

length = 1.5
width = 0.016304
height = 1.22283
hole_diameter = 0.130435
hole_spacing = 0.195652
first_hole_offset = 0.433378
num_holes = 3

# Create base solid, center at origin
result = cq.Workplane('XY').box(length, width, height)

# Calculate hole X positions (along length)
hole_xs = [-length/2 + first_hole_offset + i*hole_spacing for i in range(num_holes)]
# Holes are centered in Y (width), and pass fully through (so positioned at Z=0)

result = (
    result
    .faces('>Y')
    .workplane(centerOption="CenterOfMass")
    .pushPoints([(x, 0) for x in hole_xs])
    .hole(hole_diameter, width + 0.01)
)

result.val().exportStl("MCTS_with_Const.stl")
