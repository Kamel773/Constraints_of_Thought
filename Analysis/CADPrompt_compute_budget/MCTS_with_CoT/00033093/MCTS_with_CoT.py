import cadquery as cq

# Plate dimensions
length = 1.16102
width = 0.0729
height = 1.5

# Hole parameters
hole_dia = 0.072899
left_offset = 0.252909  # from left edge
right_offset = 0.127776  # from right edge
hole_y_from_top = 0.595655  # from top edge

# Calculate hole centers relative to plate origin (centered at (0,0))
x_left = -length/2 + left_offset
x_right = length/2 - right_offset
y_hole = width/2 - hole_y_from_top

# Build the plate
result = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
    .faces('>Z')
    .workplane()
    .pushPoints([(x_left, y_hole), (x_right, y_hole)])
    .hole(hole_dia)
)

result.val().exportStl("MCTS_with_CoT.stl")