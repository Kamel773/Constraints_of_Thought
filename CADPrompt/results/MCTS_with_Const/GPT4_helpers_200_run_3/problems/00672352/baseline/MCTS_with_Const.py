import cadquery as cq

length = 0.75
width = 0.375
height = 0.015611
hole_diameter = 0.09375
padding = 0.015625

# Create the base rectangle and extrude to height
grp = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate center of the hole (top right, padding from edges)
hole_x = (length / 2) - padding
hole_y = (width / 2) - padding

# Add the hole
result = (
    grp.faces(">Z")
    .workplane()
    .center(hole_x, hole_y)
    .hole(hole_diameter)
)

result.val().exportStl("MCTS_with_Const.stl")