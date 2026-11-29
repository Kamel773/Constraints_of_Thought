from cadquery import cq

# Step 1: Sketch a right triangle with a base length of 1.04094 units and a height of 0.465517 units.
result = (cq.Workplane("XY")
             .moveTo(0, 0)
             .lineTo(1.04094, 0)
             .lineTo(0, 0.465517)
             .close()
             # Step 2: Extrude the sketched right triangle by 0.75 units to form a 3D object.
             .extrude(0.75)
             # Step 3 & 4: Position and align the 3D object (in this case, no additional positioning or alignment is required)
            )

# Export the result as an STL file
result.val().exportStl("MCTS.stl")