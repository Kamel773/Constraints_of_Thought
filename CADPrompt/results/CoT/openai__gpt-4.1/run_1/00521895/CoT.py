import cadquery as cq

# Step 1: Create the rectangular prism
length = 1.0
width = 0.75
height = 0.75

rect_prism = cq.Workplane("XY").box(length, width, height)

# Step 2: Create the hollow cylinder (tube)
cyl_diameter = 0.5
cyl_height = height
wall_thickness = 0.05  # You can change this value for the thickness of the cylinder wall

# Solid cylinder
cylinder = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
)
# Inner cylinder for hollowing
inner_cylinder = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle((cyl_diameter / 2) - wall_thickness)
    .extrude(cyl_height)
)
hollow_cylinder = cylinder.cut(inner_cylinder)

# Step 3: Position the hollow cylinder at the center of the rectangle
# (Already centered on XY plane)

# Step 4: Combine the hollow cylinder with the rectangular prism
result = rect_prism.union(hollow_cylinder)

# Export as STL
result.val().exportStl("CoT.stl")