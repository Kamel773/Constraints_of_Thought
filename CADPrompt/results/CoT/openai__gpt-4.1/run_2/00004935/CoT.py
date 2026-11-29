import cadquery as cq

# Step 1: Create the base (larger) cylinder
base_diameter = 1.5
base_height = 0.114796
base_cylinder = cq.Workplane("XY").circle(base_diameter / 2).extrude(base_height)

# Step 2: Create the top (smaller) cylinder
small_diameter = 1.17857
small_height = 0.306123
# Position the smaller cylinder on top of the base cylinder
small_cylinder = (
    cq.Workplane("XY")
    .circle(small_diameter / 2)
    .extrude(small_height)
    .translate((0, 0, base_height))
)

# Step 3: Combine the two cylinders
result = base_cylinder.union(small_cylinder)

# Step 4: Export as STL
result.val().exportStl("CoT.stl")