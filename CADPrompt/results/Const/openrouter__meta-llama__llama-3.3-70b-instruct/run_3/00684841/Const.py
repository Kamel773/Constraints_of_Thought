from cadquery import cq

# Step 1: Create a sketch of a minor sector of a circle with a radius of 0.18 units on the XZ plane.
result = cq.Workplane("XZ").circle(0.18).sector(0, 90)

# Step 2: Extrude the sketch along a path defined by a rectangle with dimensions 0.0075 by 0.750037 units, centered at (-0.00375, 0) on the XY plane.
rect = cq.Workplane("XY").rect(0.0075, 0.750037).center(-0.00375, 0)
result = result.sweep(rect)

# Step 3: Create a sketch of another sector, centered at the same point, but with a marginally smaller radius of 0.18 units.
sector2 = cq.Workplane("XZ").circle(0.179).sector(0, 90)

# Step 4: Negatively extrude the second sketch through the original object to cut out the inside.
result = result.cut(sector2.sweep(rect))

# Step 5: Translate the final object to (0.180047, -0.375015, 0).
result = result.translate((0.180047, -0.375015, 0))

# Step 6: Rotate the final object 180 degrees around the Z-axis.
result = result.rotate((0, 0, 1), 180)

# Export the result as an STL file
result.val().exportStl("Const.stl")