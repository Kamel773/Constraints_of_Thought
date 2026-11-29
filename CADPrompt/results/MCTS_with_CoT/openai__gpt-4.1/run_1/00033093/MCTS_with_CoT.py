import cadquery as cq

# Plate dimensions
length = 1.16102
width = 0.0729
height = 1.5

# Hole parameters
hole_diameter = 0.072899
left_hole_offset = 0.252909  # from left edge
right_hole_offset = 0.127776  # from right edge
hole_top_offset = 0.595655  # from top edge

# Calculate positions (centered at (0,0) in XY)
# Plate center is at (0,0), so X: -length/2 to +length/2, Y: -width/2 to +width/2
left_hole_x = -length/2 + left_hole_offset
right_hole_x = length/2 - right_hole_offset
hole_y = width/2 - hole_top_offset

# Start modeling
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
    .faces("<Z").workplane()
    .pushPoints([(left_hole_x, hole_y), (right_hole_x, hole_y)])
    .hole(hole_diameter)
)

result.val().exportStl("MCTS_with_CoT.stl")