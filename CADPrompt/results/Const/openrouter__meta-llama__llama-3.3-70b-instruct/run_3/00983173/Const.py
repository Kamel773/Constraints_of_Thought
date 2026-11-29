from cadquery import cq

# Step 1: Create a square base with specified dimensions.
result = cq.Workplane("XY").rect(1.3125, 1.3125)

# Step 2: Extrude the square base to the specified height.
result = result.extrude(0.0625)

# Step 3: Create four tiny circular holes near the corners of the square.
result = (result
     .faces("<Z").workplane()
     .pushPoints([(0.1, 0.1), (0.1, 1.2125), (1.2125, 0.1), (1.2125, 1.2125)])
     .hole(0.025)
     )

# Step 4: Create a hollow cylinder with specified dimensions.
hollow_cylinder = (cq.Workplane("XY")
                    .circle(0.5).extrude(0.6875)
                    - cq.Workplane("XY")
                    .circle(0.46875).extrude(0.6875)
                    )

# Step 5: Position the cylinder to intersect the square in the middle.
result = result.union(hollow_cylinder.translate((0, 0, -0.3125)))

# Step 6: Translate the entire assembly slightly in the Z-axis.
result = result.translate((0, 0, 0.03125))

# Export the result as an STL file.
result.val().exportStl("Const.stl")