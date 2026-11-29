import cadquery as cq

# Dimensions
length = 1.5
width = 1.2
height = 0.15

large_hole_dia = 0.675
small_hole_dia = 0.1968
edge_offset = 0.033  # Distance from left/right edge to small hole center

# Calculate small hole X positions
left_hole_x = -length / 2 + edge_offset
right_hole_x = length / 2 - edge_offset
hole_y = 0  # centered in Y

# Start modeling
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
    # Central large hole
    .faces("+Z").workplane(centerOption="CenterOfMass")
    .hole(large_hole_dia)
    # Left small hole
    .faces("+Z").workplane(centerOption="CenterOfMass")
    .pushPoints([(left_hole_x, hole_y), (right_hole_x, hole_y)])
    .hole(small_hole_dia)
)

# Export as STL
result.val().exportStl("MCTS.stl")