from cadquery import cq

cq = cq
# Create a workplane to draw on
workplane = cq.Workplane("XY")

# Draw a square with dimensions 1.5 units by 1.5 units
outer_square = workplane.rect(1.5, 1.5).extrude(0.023438)

# Create a new workplane at the same position as the original square
inner_workplane = cq.Workplane("XY")

# Draw a square with dimensions reduced by a margin of 0.05625 units on each side
inner_square = inner_workplane.rect(1.5 - 2 * 0.05625, 1.5 - 2 * 0.05625).extrude(0.023438)

# Combine the two squares
result = outer_square.cut(inner_square)

# Save the result to an STL file
result.val().exportStl("ToT.stl")