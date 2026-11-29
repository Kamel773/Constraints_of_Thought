from cadquery import cq

# Step 1: Create a circle for the base of the thermometer
thermometer_base = cq.Workplane("XY").circle(0.15 / 2).extrude(0.0375)

# Step 2 & 3: Define the dimensions of the rectangular thermometer body and extrude the circle to form a small cylinder
# Already done in step 1

# Step 4 & 5: Position the rectangle at the top edge of the circle and extrude the rectangle to form the thermometer body
thermometer_body = (cq.Workplane("XY")
                     .rect(0.691425, 0.093715)
                     .extrude(0.02625)
                     .translate((0, 0, 0.0375 - 0.02625))
                     .union(thermometer_base))

# Step 6: Rotate the entire assembly for proper orientation
assembly = thermometer_body.rotate((0, 0, 0), (0, 1, 0), 90)

# Export the assembly as an STL file
assembly.val().exportStl("Const.stl")