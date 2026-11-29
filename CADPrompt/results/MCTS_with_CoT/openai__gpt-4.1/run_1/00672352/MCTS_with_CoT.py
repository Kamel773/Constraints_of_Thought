import cadquery as cq

length = 0.75
width = 0.375
height = 0.015611
hole_dia = 0.09375
padding = 0.015625

# Create base rectangle and extrude
result = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
)

# Calculate center coordinates for the hole (top right corner, padding from edges)
hole_x = (length / 2) - padding
hole_y = (width / 2) - padding

# Add the hole on the top face
top_face = result.faces('>Z')
result = (
    top_face.workplane()
    .pushPoints([(hole_x, hole_y)])
    .hole(hole_dia)
)

result.val().exportStl("MCTS_with_CoT.stl")