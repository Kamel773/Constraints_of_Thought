import cadquery as cq

# Dimensions
length = 1.23418  # Prism length
width = 0.617188  # Prism width
height = 0.75     # Prism height

cyl_height = 0.140625
cyl_diam = 0.380469
cyl_radius = cyl_diam / 2

padding = 0.118359

# 1. Create the rectangular prism (Lego block base)
lego = cq.Workplane("XY").box(length, width, height)

# 2. Calculate positions for the two cylinders
# They are parallel to each other along the Y axis and positioned symmetrically at the bottom
# Centered along width (y = 0)
# For x positions:
# The distance between the centers of the two cylinders is:
#    (length - 2*padding - cyl_diam)
# The centers are at: 
#    x1 = -0.5*length + padding + cyl_radius
#    x2 = +0.5*length - padding - cyl_radius
x1 = -0.5*length + padding + cyl_radius
x2 =  0.5*length - padding - cyl_radius
y = 0
z = -0.5*height - 0.5*cyl_height  # At the bottom of the prism

# 3. Add the two cylinders
lego = (
    lego
    .faces("<Z")  # Select the bottom face
    .workplane(centerOption="CenterOfBoundBox")
    .pushPoints([(x1, y), (x2, y)])
    .circle(cyl_radius)
    .extrude(-cyl_height)
)

# 4. Export as STL
lego.val().exportStl("CoT_RS.stl")
