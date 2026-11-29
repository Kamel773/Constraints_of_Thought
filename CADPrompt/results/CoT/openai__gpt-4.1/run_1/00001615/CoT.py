import cadquery as cq

# Cylinder parameters
cylinder_height = 1.5
cylinder_diameter = 0.6
cylinder_radius = cylinder_diameter / 2

# Cut parameters
cut_length = 0.235  # approx 1/4th the diameter
cut_width = cylinder_diameter  # equal to cylinder diameter
cut_height = 0.292  # approx 1/5th the height

# Create the base cylinder
result = cq.Workplane("XY").circle(cylinder_radius).extrude(cylinder_height)

# Position the rectangular cut so its center aligns with the cylinder's center in X and Y,
# and its top face is flush with the cylinder's top (Z = cylinder_height).
# The box is extruded downwards from the top center.
box_center_z = cylinder_height - (cut_height / 2)

cut_box = (
    cq.Workplane("XY")
    .center(0, 0)
    .box(cut_length, cut_width, cut_height)
    .translate((0, 0, box_center_z))
)

# Subtract the box from the cylinder
result = result.cut(cut_box)

# Export the result to STL
result.val().exportStl("CoT.stl")