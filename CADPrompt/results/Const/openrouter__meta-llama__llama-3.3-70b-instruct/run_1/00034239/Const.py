from cadquery import cq

# Define the dimensions of the rectangular prism
length = 1.5
width = 1.2
height = 0.15

# Create the rectangular prism base
rectangular_prism = cq.Workplane("XY").rect(length, width).extrude(height)

# Define the center of the rectangular prism
center_x = length / 2
center_y = width / 2
center_z = height / 2

# Define the large hole parameters
large_hole_diameter = 0.675
large_hole_radius = large_hole_diameter / 2
large_hole_center = (center_x, center_y, center_z)

# Extrude the large circular hole at the center of the prism
large_hole = cq.Workplane("XY").circle(large_hole_radius).extrude(height)

# Calculate positions for the smaller holes on the left and right sides
small_hole_distance_from_edge = 0.033
left_small_hole_x = center_x - (width / 2) + small_hole_distance_from_edge
right_small_hole_x = center_x + (width / 2) - small_hole_distance_from_edge

# Define the small hole parameters
small_hole_diameter =0.1968
small_hole_radius = small_hole_diameter /2
left_small_hole_center = (left_small_hole_x, center_y, center_z)
right_small_hole_center = (right_small_hole_x, center_y, center_z)

# Extrude smaller circular holes at the calculated positions
left_small_hole = cq.Workplane("XY").circle(small_hole_radius).center(left_small_hole_x, center_y).extrude(height)
right_small_hole = cq.Workplane("XY").circle(small_hole_radius).center(right_small_hole_x, center_y).extrude(height)

# Combine all geometric elements using Boolean operations to form the final object
final_object = rectangular_prism - large_hole - left_small_hole - right_small_hole

# Export the final object as an STL file
final_object.val().exportStl("Const.stl")