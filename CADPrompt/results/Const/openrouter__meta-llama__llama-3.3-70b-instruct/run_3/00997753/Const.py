from cadquery import cq

# Step 1: Create a square sketch with rounded corners as the base of the baking mold.
result = (cq.Workplane("XY")
           .rect(1.5, 1.5)
           .fillet(0.157235)
           )

# Step 2: Extrude the square sketch to a specified height to form the outer mold.
result = result.extrude(0.655147)

# Step 3: Create a new square sketch for the inner hollow space centered at the same point as the original square.
inner_square = (cq.Workplane("XY")
                .rect(1.44759, 1.44759)
                .fillet(0.13103)
                )

# Step 4: Negatively extrude the inner square sketch to create the hollow space within the mold.
result = result.faces("<Z").workplane().newObject([inner_square]).cutBlind(-0.655147)

# Step 5: Translate the final object vertically by half the height of the extrusion for proper centering.
result = result.translate((0, 0, 0.655147 / 2))

# Export the final object as an STL file.
result.val().exportStl("Const.stl")