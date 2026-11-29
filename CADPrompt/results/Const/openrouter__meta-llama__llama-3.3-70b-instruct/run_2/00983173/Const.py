from cadquery import cq

# Step 1: Create a square base plate with specified dimensions.
result = cq.Workplane("XY").rect(1.3125, 1.3125)

# Step 2: Extrude the square base plate to the specified height.
result = result.extrude(0.0625)

# Step 3: Create four tiny circular holes near each corner of the square.
hole1 = cq.Workplane("XY").circle(0.025).extrude(-0.0625)
hole2 = cq.Workplane("XY").circle(0.025).extrude(-0.0625)
hole3 = cq.Workplane("XY").circle(0.025).extrude(-0.0625)
hole4 = cq.Workplane("XY").circle(0.025).extrude(-0.0625)
result = result - hole1.translate((0.0625, 0.0625, 0)) - hole2.translate((0.0625, -0.0625, 0)) - hole3.translate((-0.0625, -0.0625, 0)) - hole4.translate((-0.0625, 0.0625, 0))

# Step 4: Create a hollow cylinder with specified outer and inner diameters.
cylinder = cq.Workplane("XY").circle(0.5).extrude(0.6875) - cq.Workplane("XY").circle(0.46875).extrude(0.6875)

# Step 5: Position the cylinder to intersect the square in the middle and extend through it.
cylinder = cylinder.translate((0, 0, -0.3125))
result = result.union(cylinder)

# Step 6: Translate the entire assembly slightly in the Z-axis.
result = result.translate((0, 0, 0.03125))

# Export the result as an STL file.
result.val().exportStl("Const.stl")