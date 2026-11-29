import cadquery as cq

# Parameters
g_length = 0.25   # length of the rectangle
g_width = 0.75    # width of the rectangle
g_height = 0.02   # height of the rectangle
cyl_dia = 0.07    # diameter of the cylinders
cyl_height = 0.04 # height of the cylinders

# Start a new workplane at the origin
result = (
    cq.Workplane("XY")
    # Draw rectangle
    .rect(g_length, g_width)
    .extrude(g_height)
)

# Placement for cylinders: on one end (let's use the -g_length/2 side)
# Place cylinders next to each other, centered in width
# The centers are spaced so the cylinders touch but do not overlap
# Place both cylinders fully on the rectangle

# Let's position their centers symmetrically about the mid-width axis,
# at x = -g_length/2 + cyl_dia/2 + small offset (to ensure they are on top)
offset_x = -g_length/2 + cyl_dia/2 + 0.01
spacing = cyl_dia  # cylinders are next to each other, just touching
first_cyl_center = (offset_x, -cyl_dia/2)
second_cyl_center = (offset_x, cyl_dia/2)

# Draw the two small cylinders on top of the rectangle
result = (
    result.faces(">Z")
    .workplane()
    .pushPoints([first_cyl_center, second_cyl_center])
    .circle(cyl_dia/2)
    .extrude(cyl_height)
)

# Export the result
result.val().exportStl("CoT_RS.stl")
