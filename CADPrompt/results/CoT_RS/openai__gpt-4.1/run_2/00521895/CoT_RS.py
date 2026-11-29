import cadquery as cq

# Step 1: Create the rectangular prism
length = 1.0
width = 0.75
height = 0.75

box = cq.Workplane("XY").box(length, width, height)

# Step 2: Create the hollow cylinder (tube) at the center of the rectangle
cyl_diameter = 0.5
cyl_height = height
cyl_wall = 0.01  # Small wall to make it hollow (if needed)

# Outer cylinder
outer_cyl = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle(cyl_diameter/2)
    .extrude(cyl_height)
)
# Inner cylinder (to hollow out)
inner_cyl = (
    cq.Workplane("XY")
    .center(0, 0)
    .circle((cyl_diameter/2) - cyl_wall)
    .extrude(cyl_height)
)
hollow_cyl = outer_cyl.cut(inner_cyl)

# Step 3: Combine the box and the hollow cylinder
result = box.union(hollow_cyl)

# Export the result as STL
result.val().exportStl("CoT_RS.stl")