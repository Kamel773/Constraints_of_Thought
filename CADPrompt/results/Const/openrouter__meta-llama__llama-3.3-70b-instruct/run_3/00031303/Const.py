from cadquery import cq

# Step 1: Create a rectangular base with a length and width of 0.75 units.
rect = cq.Workplane("XY").rect(0.75, 0.75)

# Step 2: Extrude the rectangular base to a height of 0.375 units.
rect = rect.extrude(0.375)

# Step 3: Fillet the edges of the extruded rectangular base with a smaller fillet radius.
rect = rect.edges().fillet(0.05)

# Step 4: Extrude the U-shaped sketch to a height of 0.16071 units.
U_shape = rect.faces("<Z").extrude(0.16071)

# Step 5: Calculate the diameter of the circular cutout as 1/4th the size of the semi-circle's diameter.
diameter_cutout = 0.75 * 0.25

# Step 6: Create a circular cutout at the center of the semi-circle with the calculated diameter and the same height as the extrusion.
cutout = cq.Workplane("XY").circle(diameter_cutout/2).extrude(0.16071)

# Step 7: Perform the circular cutout from the extruded U-shaped object.
result = U_shape.cut(cutout)

# Save the result as an STL file
result.val().exportStl("Const.stl")