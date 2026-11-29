from cadquery import cq

cq = cq
# Create a workplane to build the model on
wp = cq.Workplane("XY")

# Create an extruded rectangle
rect = (wp.rect(0.333333, 0.066667).extrude(0.083333))

# Create a cylinder and position it on one side of the rectangle
cyl = (wp.moveTo(0.333333 - 0.022222 - 0.001, 0.066667 / 2).circle(0.022222).extrude(0.666667 + 0.083333))

# Combine the rectangle and cylinder
result = rect.union(cyl)

# Save the result to an STL file
result.val().exportStl("ToT.stl")