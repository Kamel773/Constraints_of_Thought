import cadquery as cq

# Parameters
length = 0.25      # X direction (thickness)
width = 0.75       # Y direction (long side)
height = 0.02      # Base plate height
cyl_diameter = 0.07
cyl_radius = cyl_diameter / 2
cyl_height = 0.04
num_cylinders = 2

# Determine spacing between cylinder centers (tangent)
cylinder_spacing = cyl_diameter  # tangent, no clearance

# Build base plate on XY, lower face on XY plane
base = cq.Workplane("XY").box(length, width, height)

# Top face center is at (0, 0, height/2); top face Z = +height/2
# Place cylinders on the end at x = -length/2
cyl_x = -length/2  # x position for both cylinders (on the short end)

# Arrange cylinders side by side along Y axis, centered about Y=0
center_y = 0
spacing = cylinder_spacing

y_offsets = [center_y - spacing/2, center_y + spacing/2]

# Select the top face that is at x = -length/2 (i.e., the left end face)
# The face selector ">X" picks the face with the maximum X, so for -length/2 use "<X"
wp_cyls = base.faces("<X").workplane(centerOption="CenterOfMass")

# Draw and extrude two cylinders (each at corresponding y offset)
for y in y_offsets:
    wp_cyls = wp_cyls.center(0, y).circle(cyl_radius)

# Extrude both circles in one go (they are drawn on the same workplane)
result = wp_cyls.extrude(cyl_height, combine=True)

# Export STL
result.val().exportStl("Const.stl")