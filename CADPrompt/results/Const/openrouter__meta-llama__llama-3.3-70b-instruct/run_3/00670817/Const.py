from cadquery import cq

# Step 1: Draw a sketch of a circle with a specific diameter
result = cq.Workplane("XY").circle(1.5 / 2).extrude(0.113636)

# Step 2: Extrude the circle vertically to form a solid cylinder
# Already done in Step 1

# Step 3: Create a circular hole at the center of the cylinder
hole = cq.Workplane("XY").circle(0.738636 / 2).extrude(0.113636)
result = result.cut(hole)

# Step 4: Extend the hole through the entire height of the cylinder
# Already done in Step 3

# Export the result as an STL file
result.val().exportStl("Const.stl")