import cadquery as cq

# Parameters
outer_diameter = 0.07812
inner_diameter = 0.046741
height = 0.75

# Step 1: Create the outer cylinder
outer_cylinder = cq.Workplane("XY").circle(outer_diameter / 2).extrude(height)

# Step 2: Create the inner cylinder (for hollowing)
inner_cylinder = cq.Workplane("XY").circle(inner_diameter / 2).extrude(height)

# Step 3: Both cylinders are already concentric as constructed

# Step 4: Subtract the inner cylinder from the outer to make it hollow
hollow_cylinder = outer_cylinder.cut(inner_cylinder)

# Step 5: Translate the hollow cylinder up by half its height to center it vertically
result = hollow_cylinder.translate((0, 0, height / 2))

# Export the result as STL
result.val().exportStl("Const.stl")