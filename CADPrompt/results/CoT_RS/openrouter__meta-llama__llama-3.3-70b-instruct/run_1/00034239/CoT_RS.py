from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(1.5, 1.2).extrude(0.15)

# Create the large circular hole
large_hole = cq.Workplane("XY").circle(0.675/2).extrude(0.15)

# Create the two smaller circular holes
small_hole = cq.Workplane("XY").circle(0.1968/2).extrude(0.15)

# Position the large hole in the center of the rectangle
result = result - large_hole

# Position the two smaller holes on the left and right sides of the large central hole
result = (result - small_hole.translate([(1.5/2 - 0.675/2 - 0.1968/2 - 0.033), 0, 0])) - small_hole.translate([(1.5/2 + 0.675/2 + 0.1968/2 + 0.033), 0, 0])

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")