from cadquery import cq

# Create the main rectangular prism
main_prism = (cq.Workplane("XY")
              .rect(0.75, 0.28043)
              .extrude(0.02045)
               )

# Create the smaller rectangular cut-out
small_cut = (cq.Workplane("XY")
            .rect(0.318403, 0.157741)
            .extrude(0.02045)
             )

# Position the cut-out within the main prism
# Center along the length of the larger rectangle
x_offset = (0.75 - 0.318403) / 2
# Offset slightly above the midpoint of its width
y_offset = (0.28043 / 2) + 0.021963
z_offset = 0

# Subtract the cut-out from the main prism
main_prism_with_cut = main_prism - small_cut.translate((x_offset, y_offset, z_offset))

# Rotate the entire part by -90 degrees around the x-axis
rotated_part = main_prism_with_cut.rotate((1, 0, 0), (0, 0, 0), -90)

# Adjust the position so that it is centered and aligned properly in the 3D space
final_part = rotated_part.translate((0, 0, -0.02045 / 2))

# Save the final part to an STL file
final_part.val().exportStl("CoT.stl")