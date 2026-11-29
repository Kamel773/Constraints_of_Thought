from cadquery import cq

# Define the dimensions
length = 1.49973
width = 0.16071
extrusion_height = 0.05357
hole_diameter = 0.080357

# Create a rectangular base plate with specified dimensions
rect = cq.Workplane("XY").rect(length, width).extrude(extrusion_height)

# Add semi-circular ends to the rectangular base plate
semi_circular_end_diameter = width
shape = rect.faces().fillet(semi_circular_end_diameter / 2)

# Create a hole near the center of one of the semi-circular ends
hole_position_1 = [0.25 * length, 0.5 * width, 0]
hole_1 = shape.faces("<Z").hole(hole_diameter)

# Create another hole near the center of the other semi-circular end
hole_position_2 = [0.75 * length, 0.5 * width, 0]
result = hole_1.faces("<Z").hole(hole_diameter)

# Save the result as an STL file
result.val().exportStl("Const.stl")