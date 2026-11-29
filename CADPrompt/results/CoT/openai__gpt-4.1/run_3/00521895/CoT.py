import cadquery as cq

# Step 1: Create the rectangular prism
length = 1.0
width = 0.75
height = 0.75

box = cq.Workplane('XY').box(length, width, height)

# Step 2: Create the hollow cylinder (tube)
cyl_dia = 0.5
cyl_height = height
wall_thickness = 0.05  # Thin wall for hollow cylinder

# The cylinder is centered on the box (at origin)
cylinder = (
    cq.Workplane('XY')
    .circle(cyl_dia / 2)
    .circle((cyl_dia / 2) - wall_thickness)
    .extrude(cyl_height)
)

# Step 3: Combine the box and the hollow cylinder
result = box.union(cylinder)

# Step 4: Export to STL
result.val().exportStl("CoT.stl")
