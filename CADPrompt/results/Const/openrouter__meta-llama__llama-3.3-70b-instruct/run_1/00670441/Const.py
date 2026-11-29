from cadquery import cq

# Step 1: Create a regular octagon with each side measuring 1.00328 units
octagon = cq.Workplane("XY").polygon(8, 1.00328)

# Step 2: Extrude the octagon to a height of 0.271665 units
extruded_octagon = octagon.extrude(0.271665)

# Step 3: Rotate the object 22.4 degrees around the Z-axis
rotated_octagon_z = extruded_octagon.rotate((0, 0, 1), (0, 0, 0), 22.4)

# Step 4: Rotate the object -90 degrees around the X-axis
rotated_octagon_x = rotated_octagon_z.rotate((1, 0, 0), (0, 0, 0), -90)

# Step 5: Translate the object to the position (-0.176576, 0, 0.286546)
translated_octagon = rotated_octagon_x.translate((-.176576, 0, 0.286546))

# Save the output as an STL file
result = translated_octagon.val()
result.exportStl("Const.stl")