import cadquery as cq

# Step 1: Create the main solid cylinder (outer dimensions)
outer_diameter = 0.85714
height = 0.75
outer_cylinder = cq.Workplane("XY").circle(outer_diameter / 2).extrude(height)

# Step 2: Create the concentric inner cylinder (for the hollow section)
inner_diameter = 0.535714
inner_cylinder = cq.Workplane("XY").circle(inner_diameter / 2).extrude(height)

# Step 3: Subtract inner cylinder from outer to create the hollow cylinder
hollow_cylinder = outer_cylinder.cut(inner_cylinder)

# Export the result as STL
hollow_cylinder.val().exportStl("Const.stl")