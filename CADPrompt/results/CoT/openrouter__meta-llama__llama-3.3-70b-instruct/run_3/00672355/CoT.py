from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").circle(0.475).extrude(0.475)

# Calculate the width of the rectangle (4/5th the diameter of the circle)
rectangle_width = 0.95 * 4 / 5

# Draw a rectangle with a width of approximately 0.76 units and a length of 0.7 units
rectangle = cq.Workplane("XY").rect(rectangle_width, 0.7, centered=True)

# Extrude the rectangle vertically to a height of 0.0275 units
rectangle_extruded = rectangle.extrude(0.0275)

# Translate the rectangle to the top surface of the cylinder
rectangle_translated = rectangle_extruded.translate((0, 0, 0.475))

# Extrude the translated rectangle vertically to about half the height of the cylinder (approximately 0.2375 units)
final_rectangle = rectangle_translated.faces("<Z").extrude(-0.2375)

# Add the final rectangle to the assembly
result = result.union(final_rectangle)

# Save the output as an STL file
result.val().exportStl("CoT.stl")