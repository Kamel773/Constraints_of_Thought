import cadquery as cq

# Step 1: Create the rectangular prism
length = 1.0
width = 0.75
height = 0.75
rect_prism = cq.Workplane("XY").box(length, width, height)

# Step 2: Create the hollow cylinder (tube) positioned at the center
cyl_diameter = 0.5
cyl_height = height
wall_thickness = 0.01  # Small wall thickness for hollowing

# Create outer cylinder
outer_cyl = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
)
# Create inner cylinder (to subtract)
inner_cyl = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle((cyl_diameter / 2) - wall_thickness)
    .extrude(cyl_height + 2*wall_thickness)
    .translate((0, 0, -wall_thickness))
)
# Hollow cylinder
hollow_cyl = outer_cyl.cut(inner_cyl)

# Step 3: Combine the rectangular prism and hollow cylinder (union)
result = rect_prism.union(hollow_cyl)

# Step 4: Export as STL
result.val().exportStl("CoT_RS.stl")
