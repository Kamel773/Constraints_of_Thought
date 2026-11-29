from cadquery import cq

# Create the base rectangle
base_rect = cq.Workplane('XY').rect(0.5, 0.75).extrude(0.15)

# Create the upper rectangle
upper_rect = cq.Workplane('XY').rect(0.5, 0.35).translate((0, 0.2, 0.15)).extrude(0.15)

# Create a circular hole through the center of the upper rectangle
hole = cq.Workplane('XY').circle(0.1).extrude(-0.3)

# Combine the base and upper rectangles
tiered_rect = base_rect.union(upper_rect)

# Subtract the hole from the tiered rectangle
tiered_rect_with_hole = tiered_rect.cut(hole)

# Center the model at the origin
centered_model = tiered_rect_with_hole.translate((0, -0.2, -0.075))

# Save the model as an STL file
centered_model.val().exportStl("CoT.stl")