import cadquery as cq

# Step 1: Create the base cylinder
base_diameter = 1.5
base_height = 0.114796
base_cylinder = cq.Workplane("XY").circle(base_diameter/2).extrude(base_height)

# Step 2: Create the top (smaller) cylinder
small_diameter = 1.17857
small_height = 0.306123
# Step 3: Concentric on XY, Step 4: Place on top of base
small_cylinder = (
    cq.Workplane("XY")
    .circle(small_diameter/2)
    .extrude(small_height)
    .translate((0, 0, base_height))
)

# Step 5: Fuse the two cylinders
final_object = base_cylinder.union(small_cylinder)

# Export
final_object.val().exportStl("Const.stl")