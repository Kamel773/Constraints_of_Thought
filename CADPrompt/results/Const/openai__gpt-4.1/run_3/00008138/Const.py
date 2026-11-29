import cadquery as cq

# Parameters
outer_diameter = 0.07812
inner_diameter = 0.046741
height = 0.75

# Step 1: Create the outer cylinder
outer_cyl = cq.Workplane("XY").circle(outer_diameter / 2).extrude(height)

# Step 2: Create the inner cylinder
inner_cyl = cq.Workplane("XY").circle(inner_diameter / 2).extrude(height)

# Step 3: Inner cylinder is already concentric with outer cylinder (same base, same axis)

# Step 4: Subtract inner from outer to make it hollow
hollow_cyl = outer_cyl.cut(inner_cyl)

# Step 5: Translate the hollow cylinder along Z by half its height to center it vertically
hollow_cyl = hollow_cyl.translate((0, 0, height / 2))

# Export as STL
hollow_cyl.val().exportStl("Const.stl")