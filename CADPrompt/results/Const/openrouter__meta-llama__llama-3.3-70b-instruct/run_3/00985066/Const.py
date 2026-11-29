from cadquery import cq

# Define the dimensions of the upright columns
length_upright = 0.05
width_upright = 0.35
height_upright = 0.725

# Define the dimensions of the horizontal section
length_horizontal = 1.175
width_horizontal = 0.3
height_horizontal = 0.025

# Create a sketch of the U-shaped object with the given dimensions
upright = (cq.Workplane("XY")
              .rect(length_upright, width_upright)
              .extrude(height_upright))

horizontal = (cq.Workplane("XY")
                .rect(length_horizontal, width_horizontal)
                .extrude(height_horizontal))

# Position the horizontal section at the top of the upright columns
horizontal = horizontal.translate((-(length_horizontal - length_upright) / 2, 0, height_upright))

# Combine the extruded columns and horizontal section to form the upside-down table
result = (upright.union(horizontal.translate((-(length_horizontal - length_upright) / 2, -width_upright/2 + width_horizontal/2, 0)))
           .union(upright.union(horizontal.translate((-(length_horizontal - length_upright) / 2 + length_upright, -width_upright/2 + width_horizontal/2, 0)))))

# Save the result as an STL file
result.val().exportStl("Const.stl")