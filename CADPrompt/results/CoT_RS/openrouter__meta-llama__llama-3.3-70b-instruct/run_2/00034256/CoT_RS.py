from cadquery import cq

# Create a new CadQuery assembly
assy = None

# Create a U-shaped sketch
U_shape = (cq.Workplane("XY")
              .rect(0.75, 0.3)
              .fillet(0.05)
              .extrude(0.15))

# Create a rectangle to close the open part of the U-shape
rect = (cq.Workplane("XY")
         .rect(0.75, 0.3 + 0.15)
         .extrude(0.15))

# Combine the U-shape and the rectangle
U_shape_with_rect = U_shape.union(rect)

# Create additional elements extending up to 0.45 units
additional_elements = (cq.Workplane("XY")
                       .rect(0.75, 0.3)
                       .extrude(0.45 - 0.15))

# Combine all the parts
clamping_bracket = U_shape_with_rect.union(additional_elements)

# Save the 3D object as an STL file
result = clamping_bracket.val().exportStl("CoT_RS.stl")