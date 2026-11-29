import cadquery as cq

# Step 1: Create the outer cylinder
outer_diameter = 0.85714
outer_radius = outer_diameter / 2
height = 0.75
outer_cylinder = cq.Workplane("XY").circle(outer_radius).extrude(height)

# Step 2: Create the inner cylindrical hole
inner_diameter = 0.535714
inner_radius = inner_diameter / 2
# The hole is concentric, so we just cut a circle from the same center
hollow_cylinder = outer_cylinder.circle(inner_radius).cutThruAll()

# Step 3: Export the result
hollow_cylinder.val().exportStl("Const.stl")