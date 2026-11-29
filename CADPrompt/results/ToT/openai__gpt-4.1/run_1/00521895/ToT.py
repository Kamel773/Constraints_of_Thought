import cadquery as cq

# Rectangle parameters
length = 1.0
width = 0.75
height = 0.75

# Cylinder parameters
cyl_diam = 0.5
cyl_height = height

# Create the rectangular prism
box = cq.Workplane('XY').box(length, width, height)

# Create the hollow cylinder (pipe)
hollow_cyl = (
    cq.Workplane('XY')
    .center(0, 0)
    .circle(cyl_diam/2)
    .extrude(cyl_height)
)

# Subtract the cylinder from the prism to make a hollow cylinder inside
result = box.cut(hollow_cyl)

# Export to STL
result.val().exportStl('ToT.stl')