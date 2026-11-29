import cadquery as cq

# Dimensions
g_length = 1.5
width = 0.52105
height = 0.15789

# Semi-circle diameter calculation
d_extra = 0.067116
diameter = (g_length / 2) + 2 * d_extra  # 0.75 + 0.134232 = 0.884232

diameter = 1.701232  # As specified for precision
radius = diameter / 2

# Create the long rectangular prism
prism = cq.Workplane("XY").box(g_length, width, height)

# Position: Prism is centered at (0, 0, 0)
# We want to cut a semi-cylinder (extruded semi-circle) through the center of one of the longer faces (let's choose the positive Y face)

# To do this, we will create a 2D semi-circle profile on the Y+ face's center (i.e., at x=0, y=width/2, z=0)
# The semi-circle will be oriented such that its diameter is parallel to the X axis, and it is centered on the face.

# Start a new workplane on the Y+ face
semi_cyl = (
    cq.Workplane("YZ")
    .transformed(offset=(0, width/2, 0))
    .center(0, 0)
    .moveTo(-radius, 0)
    .threePointArc((0, radius), (radius, 0))
    .lineTo(-radius, 0)
    .close()
    .extrude(-height, both=False)
)

# Cut the semi-cylinder from the box
final = prism.cut(semi_cyl)

# Export as STL
final.val().exportStl("CoT_RS.stl")