import cadquery as cq

# Step 1: Create the rectangular prism (box)
length = 1.0
width = 0.75
height = 0.75
box = cq.Workplane("XY").box(length, width, height)

# Step 2: Create the hollow cylinder (tube) centered on the rectangle
cyl_diameter = 0.5
cyl_height = height
# Create the outer cylinder
outer_cyl = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(cyl_diameter / 2)
    .extrude(cyl_height)
)
# Create the inner cylinder (make it hollow by subtracting)
# Here, let's make a wall thickness of 0.05 units
wall_thickness = 0.05
inner_diameter = cyl_diameter - 2 * wall_thickness
inner_cyl = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(inner_diameter / 2)
    .extrude(cyl_height)
)
hollow_cylinder = outer_cyl.cut(inner_cyl)

# Step 3: Combine the box and the hollow cylinder (centered)
# Both are centered at the origin so can use union
result = box.union(hollow_cylinder)

# Step 4: Export as STL
result.val().exportStl("CoT_RS.stl")
