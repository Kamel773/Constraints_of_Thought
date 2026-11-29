import cadquery as cq
# Rectangle dimensions
length = 0.75
width = 0.375
height = 0.015611
# Hole parameters
hole_diameter = 0.09375
padding = 0.015625
# Create the base rectangle and extrude
result = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
)
# Calculate hole center position (top right corner)
hole_x = (length / 2) - padding
hole_y = (width / 2) - padding
# Cut the hole through the body
result = (
    result.faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .center(hole_x, hole_y)
    .hole(hole_diameter)
)
result.val().exportStl("MCTS_with_Const.stl")