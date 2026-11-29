from cadquery import cq

# Create a rectangular base plate with specified dimensions.
result = (cq.Workplane("XY").rect(1.125, 1.5).extrude(0.039474))

# Define the position and dimensions of the top hole.
hole_diameter = 0.059211
hole_length_offset = 0.108553
hole_width_offset = 0.098684
hole_height_offset = 0.019737

top_hole = (cq.Workplane("XY")
              .circle(hole_diameter/2)
              .extrude(0.039474)
              .translate((hole_length_offset, hole_width_offset, hole_height_offset)))

# Define the position and dimensions of the bottom hole.
bottom_hole = (cq.Workplane("XY")
                .circle(hole_diameter/2)
                .extrude(0.039474)
                .translate((hole_length_offset, hole_width_offset, -hole_height_offset)))

# Create the top and bottom holes by subtracting cylinders from the rectangular base plate.
result = result - top_hole - bottom_hole

# Save the result as an STL file.
result.val().exportStl("Const.stl")