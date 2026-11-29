import cadquery as cq

# Step 1: Create the rectangular prism
length = 1.0
width = 0.75
height = 0.75

rect_prism = cq.Workplane("XY").box(length, width, height)

# Step 2: Create the hollow cylinder (tube)
cyl_diameter = 0.5
cyl_radius = cyl_diameter / 2
wall_thickness = 0.05  # Set a reasonable wall thickness

# Outer cylinder
outer_cyl = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(cyl_radius)
    .circle(cyl_radius - wall_thickness)
    .extrude(height)
)

# Step 3: Combine the prism and the hollow cylinder
result = rect_prism.union(outer_cyl)

# Export as STL
result.val().exportStl("CoT.stl")