import cadquery as cq

# Step 1: Create the base (larger) cylinder
base_diameter = 1.5
base_height = 0.114796
base_cylinder = cq.Workplane("XY").circle(base_diameter / 2).extrude(base_height)

# Step 2: Create the top (smaller) cylinder
small_diameter = 1.17857
small_height = 0.306123
top_cylinder = cq.Workplane("XY").circle(small_diameter / 2).extrude(small_height)

# Step 3: Position the top cylinder on top of the base cylinder
# Translate the top cylinder upward by the height of the base cylinder
positioned_top_cylinder = top_cylinder.translate((0, 0, base_height))

# Combine both cylinders into a single solid
result = base_cylinder.union(positioned_top_cylinder)

# Export the result
result.val().exportStl("Const.stl")