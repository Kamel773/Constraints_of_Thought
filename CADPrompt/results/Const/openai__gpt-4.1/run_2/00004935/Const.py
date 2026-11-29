import cadquery as cq

# Step 1: Create the base cylinder
base_diameter = 1.5
base_height = 0.114796
base_radius = base_diameter / 2
base_cylinder = cq.Workplane("XY").circle(base_radius).extrude(base_height)

# Step 2: Create the top (smaller) cylinder
small_diameter = 1.17857
small_height = 0.306123
small_radius = small_diameter / 2
# Step 3 & 4: Position the top cylinder concentrically over the base cylinder
# The origin is already centered; translate upwards by base_height

top_cylinder = (
    cq.Workplane("XY")
    .circle(small_radius)
    .extrude(small_height)
    .translate((0, 0, base_height))
)

# Step 5: Fuse the two cylinders
result = base_cylinder.union(top_cylinder)

# Export the result
result.val().exportStl("Const.stl")