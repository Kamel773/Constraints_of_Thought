import cadquery as cq

# Base cylinder dimensions
base_diameter = 1.5
base_radius = base_diameter / 2
base_height = 0.06

# Second cylinder dimensions
second_diameter = 0.75
second_radius = second_diameter / 2
second_height = 0.375

# Rectangle cutout dimensions
rect_length = 0.21  # along X
rect_width = 0.45   # along Y
rect_height = base_height + 0.01  # slightly taller to ensure full cut
rect_padding = 0.12  # padding from the edge of the base cylinder

# Start with the base cylinder
part = (
    cq.Workplane("XY")
    .circle(base_radius)
    .extrude(base_height)
)

# Add the second, taller cylinder at the center of the first
part = (
    part
    .faces("+Z").workplane(centerOption='CenterOfMass')
    .circle(second_radius)
    .extrude(second_height)
)

# Calculate X position for the rectangle cutout
rect_center_x = (base_radius - rect_padding) - (rect_length / 2)
rect_center_y = 0  # centered along Y

# Cut the rectangle from the base cylinder
# Use workplane(offset=...) to ensure we create it on the proper face, avoiding non-coplanar error
part = (
    part
    .workplane(offset=base_height/2)  # Use a new workplane at the *top* of base cylinder
    .center(rect_center_x, rect_center_y)
    .rect(rect_length, rect_width, forConstruction=False)
    .cutBlind(-rect_height)
)

# Export the result as STL
part.val().exportStl("MCTS.stl")