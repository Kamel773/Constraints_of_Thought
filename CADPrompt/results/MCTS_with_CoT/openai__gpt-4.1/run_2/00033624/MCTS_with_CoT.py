import cadquery as cq

length = 0.21429
width = 0.75
height = 0.21429
hole_diameter = 0.05371
edge_padding = 0.048699

# Create base rectangle
result = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
)

# Calculate centers for holes along the length (long axis)
hole_offset_x = (length / 2) - edge_padding
hole_positions = [(-hole_offset_x, 0), (hole_offset_x, 0)]

# Create holes on top face
result = (
    result.faces('>Z')
    .workplane()
    .pushPoints(hole_positions)
    .hole(hole_diameter)
)

result.val().exportStl("MCTS_with_CoT.stl")