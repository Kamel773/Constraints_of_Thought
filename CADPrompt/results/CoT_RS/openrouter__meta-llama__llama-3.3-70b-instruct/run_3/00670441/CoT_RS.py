from cadquery import cq

# Create a regular octagon with each side measuring1.00328units
octagon = cq.Workplane("XY").polygon(8,1328)

# Extrude it to a height of 0.271665 units
extruded_octagon = octagon.extrude(0.271665)

# Rotate the object 22.4 degrees around the Z-axis
rotated_octagon_z = extruded_octagon.rotate((0, 0, 0), (0, 0, 1), 22.4)

# Rotate the object -90 degrees around the X-axis
rotated_octagon_x = rotated_octagon_z.rotate((0, 0, 0), (1,0, 0), -90)

# Translate it to the position (-0.176576, 0, 0.286546)
translated_octagon = rotated_octagon_x.translate((-0.176576, 0, 0.286546))

# Save the output as an STL file
translated_octagon.val().exportStl("CoT_RS.stl")