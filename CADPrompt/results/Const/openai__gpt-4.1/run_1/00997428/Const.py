import cadquery as cq

# Parameters
outer_diameter = 0.503822
outer_radius = outer_diameter / 2
outer_height = 0.75

inner_diameter = 0.426316
inner_radius = inner_diameter / 2
inner_hollow_height = 0.710526

rod_diameter = 0.05921
rod_radius = rod_diameter / 2
rod_length = 0.631579
rod_margin_from_top = 0.049342

# Step 1 & 2: Outer cylinder (bucket body)
outer_cyl = (
    cq.Workplane("XY")
    .circle(outer_radius)
    .extrude(outer_height)
)

# Step 3 & 4: Inner hollow (from the top, not through)
# Start sketching on the top face
inner_cyl = (
    cq.Workplane("XY")
    .workplane(offset=outer_height)
    .circle(inner_radius)
    .extrude(-inner_hollow_height)
)

# Step 5: Subtract inner hollow from outer shell
bucket = outer_cyl.cut(inner_cyl)

# Step 6: Create the horizontal rod (handle)
rod_z = outer_height - rod_margin_from_top
rod = (
    cq.Workplane("XZ")
    .center(0, rod_z)
    .circle(rod_radius)
    .extrude(rod_length, both=True)
)

# Step 7: Combine bucket and rod
final = bucket.union(rod)

# Export
final.val().exportStl("Const.stl")