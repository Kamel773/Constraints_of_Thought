import cadquery as cq

# Parameters
height = 0.75
outer_diameter = 0.85714
inner_diameter = 0.535714
outer_radius = outer_diameter / 2
inner_radius = inner_diameter / 2

# Step 1: Create the outer cylinder
outer_cylinder = cq.Workplane("XY").circle(outer_radius).extrude(height)

# Step 2: Create the inner (hole) cylinder (coaxial)
inner_cylinder = cq.Workplane("XY").circle(inner_radius).extrude(height)

# Step 3: Subtract the inner cylinder from the outer to make the hollow body
hollow_cylinder = outer_cylinder.cut(inner_cylinder)

# Export the result
hollow_cylinder.val().exportStl("Const.stl")