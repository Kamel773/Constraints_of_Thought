from cadquery import cq

# Define the dimensions of the rectangular base plate
length = 1.5
width = 0.016304
height = 1.22283

# Define the diameter of the cylindrical holes
hole_diameter = 0.130435

# Calculate the radius of the cylindrical holes
hole_radius = hole_diameter / 2

# Position the first hole along the length of the rectangle
first_hole_position = 0.433378
first_hole_center_x = first_hole_position + hole_radius

# Calculate the positions of the subsequent holes
hole_spacing = 0.195652
second_hole_center_x = first_hole_center_x + hole_spacing
third_hole_center_x = second_hole_center_x + hole_spacing

# Ensure the holes are centered through the width of the rectangle
hole_center_y = width / 2

# Create the rectangular base plate
rectangular_base = cq.Workplane("XY").rect(length, width).extrude(height)

# Create the three cylindrical holes
cylindrical_hole1 = cq.Workplane("XY").circle(hole_radius).extrude(height).translate((first_hole_center_x, hole_center_y, 0))
cylindrical_hole2 = cq.Workplane("XY").circle(hole_radius).extrude(height).translate((second_hole_center_x, hole_center_y, 0))
cylindrical_hole3 = cq.Workplane("XY").circle(hole_radius).extrude(height).translate((third_hole_center_x, hole_center_y, 0))

# Subtract the cylindrical holes from the rectangular base plate
final_object = rectangular_base.cut(cylindrical_hole1).cut(cylindrical_hole2).cut(cylindrical_hole3)

# Export the final object as an STL file
final_object.val().exportStl("Const.stl")