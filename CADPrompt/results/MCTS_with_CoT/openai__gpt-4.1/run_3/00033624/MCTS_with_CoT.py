import cadquery as cq

# Dimensions
length = 0.21429
width = 0.75
height = 0.21429
hole_diameter = 0.05371
edge_padding = 0.048699

# Create the base rectangle and extrude
result = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
)

# Determine Y position (centered along width)
y_center = 0

# X positions for the hole centers (from each short edge)
x1 = -length/2 + edge_padding
x2 = length/2 - edge_padding

# Place holes on the top face
result = (
    result.faces('>Z')
    .workplane()
    .pushPoints([(x1, y_center), (x2, y_center)])
    .hole(hole_diameter)
)

result.val().exportStl("MCTS_with_CoT.stl")