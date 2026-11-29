import cadquery as cq

# Dimensions
total_length = 1.5
width = 0.52105
height = 0.15789
# Calculate the semi-circle diameter
diameter = (total_length / 2) + (2 * 0.067116)  # approx 1.701232 units
radius = diameter / 2

# Create the base rectangular prism
prism = cq.Workplane("XY").box(total_length, width, height)

# Positioning: cut the semi-circle from the center of one of the long faces (side face)
# We'll choose the face at y = -width/2 (front face)
# The semi-circle will be drawn in the YZ plane, centered on the face (at x = 0, y = -width/2), and extruded through the prism's height

# The center of the semi-circle is at x=0, y=-(width/2), z=0 (center of height)
# We'll sketch a semi-circle and extrude (cut) through the height

# Create a workplane on the front face (Y = -width/2), centered at (0, -width/2, 0)
semi_cut = (
    cq.Workplane("YZ")
    .workplane(offset=-width/2)
    .center(0, 0)
    .moveTo(0, 0)  # Centered at x=0, z=0
    .radiusArc((radius, 0), radius)
    .radiusArc((0, 0), radius)  # Draw the semi-circle
    .close()
    .extrude(total_length, both=True)  # Extrude enough to cut through the entire body
)

# Cut the semi-circle from the prism
result = prism.cut(semi_cut)

# Export as STL
result.val().exportStl("CoT_RS.stl")