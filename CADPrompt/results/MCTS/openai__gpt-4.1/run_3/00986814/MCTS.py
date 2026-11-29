import cadquery as cq

# Parameters
g_length = 0.25   # Length of rectangle (X direction)
g_width = 0.75    # Width of rectangle (Y direction)
g_height = 0.02   # Height of rectangle (Z direction)
cyl_diameter = 0.07
cyl_radius = cyl_diameter / 2
cyl_height = 0.04

# Base rectangle
result = (
    cq.Workplane("XY")
    .rect(g_length, g_width)
    .extrude(g_height)
)

# Positioning the two cylinders:
# Place them on one end (let's choose the end at Y = -g_width/2)
# and center them along X as a pair, side by side.
# To place them next to each other, we space them at (center-to-center distance) = their diameter
cyl_spacing = cyl_diameter  # Center-to-center distance

# Calculate Y position (on one end):
y_cyl = -g_width/2 + cyl_radius + 0.01  # 0.01 units margin from the end

# Calculate X positions:
x_cyl1 = -cyl_spacing/2
x_cyl2 = cyl_spacing/2

# Place two cylinders on the top face
result = (
    result.faces(">Z").workplane()
    .pushPoints([(x_cyl1, y_cyl), (x_cyl2, y_cyl)])
    .circle(cyl_radius)
    .extrude(cyl_height)
)

# Export to STL
result.val().exportStl("MCTS.stl")