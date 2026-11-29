from cadquery import cq

# Create a regular octagon with each side measuring 1.00328 units
octagon = cq.Workplane("XY").polygon(8, 1.00328)

# Extrude the octagon to a height of 0.271665 units
extruded_octagon = octagon.extrude(0.271665)

# Rotate the object 22.4 degrees around the Z-axis
rotated_z = extruded_octagon.rotate((0, 0, 1), (0, 0, 0), 22.4)

# Rotate the object -90 degrees around the X-axis
rotated_x = rotated_z.rotate((1, 0, 0), (0, 0, 0), -90)

# Translate the object to the position (-0.176576, 0, 0.286546)
translated = rotated_x.translate((-.176576, 0, 0.286546))

# Export the final object as an STL file
translated.val().exportStl("Const.stl")