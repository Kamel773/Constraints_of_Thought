import cadquery as cq
length = 1.125
width = 1.5
height = 0.039474
hole_dia = 0.059211
inset_x = 0.108553
inset_y = 0.098684

# Create the base rectangle and extrude
result = (
    cq.Workplane("XY")
    .rect(length, width)
    .extrude(height)
)

# Calculate Y positions for holes (top and bottom, inset from edges)
hole_y_top = (width / 2) - inset_y
hole_y_bottom = -(width / 2) + inset_y
# X position for holes (left side, inset from left edge)
hole_x = -(length / 2) + inset_x

# Add two holes
result = (
    result.faces("<Z").workplane()
    .pushPoints([(hole_x, hole_y_top), (hole_x, hole_y_bottom)])
    .hole(hole_dia)
)

result.val().exportStl("MCTS_with_Const.stl")