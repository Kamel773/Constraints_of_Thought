import cadquery as cq

# Rectangle dimensions
length = 1.0
width = 0.75
height = 0.75

# Cylinder (hollow) dimensions
diameter = 0.5
radius = diameter / 2
cyl_height = height
wall_thickness = 0.05  # You can adjust the wall thickness here

# Create the rectangular prism
box = cq.Workplane('XY').box(length, width, height)

# Create the hollow cylinder (tube) at the center of the rectangle
hollow_cyl = (
    cq.Workplane('XY')
    .center(0, 0)
    .circle(radius)
    .circle(radius - wall_thickness)
    .extrude(cyl_height)
)

# Combine the box and the hollow cylinder
result = box.union(hollow_cyl)

# Export as STL
result.val().exportStl("ToT.stl")