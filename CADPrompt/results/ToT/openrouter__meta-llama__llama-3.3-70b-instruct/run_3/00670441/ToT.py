from cadquery import cq

# Create a regular octagon
octagon = cq.Workplane("XY").polygon(8, 1.00328)

# Extrude the octagon to a height of 0.271665 units
extruded_octagon = octagon.extrude(0.271665)

# Rotate the object 22.4 degrees around the Z-axis and -90 degrees around the X-axis
rotated_octagon = extruded_octagon.rotate((0, 0, 0), (0, 0, 1), 22.4).rotate((0, 0, 0), (1, 0, 0), -90)

# Translate the object to the position (-0.176576, 0, 0.286546)
translated_octagon = rotated_octagon.translate((-0.176576, 0, 0.286546))

# Export the result to an STL file
result = translated_octagon.val()
result.exportStl("ToT.stl")