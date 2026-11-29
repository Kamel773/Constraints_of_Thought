import cadquery as cq

# Parameters
outer_diameter = 0.07812
inner_diameter = 0.046741
height = 0.75

# Step 1: Create the outer solid cylinder
outer_cylinder = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .extrude(height)
)

# Step 2: Create the concentric inner cylinder (hollow region)
inner_cylinder = (
    cq.Workplane("XY")
    .circle(inner_diameter / 2)
    .extrude(height)
)

# Step 3: Subtract the inner cylinder from the outer to make it hollow
hollow_cylinder = outer_cylinder.cut(inner_cylinder)

# Step 4: Center the hollow cylinder vertically by translating along Z by half the height
hollow_cylinder = hollow_cylinder.translate((0, 0, height / 2))

# Export STL
hollow_cylinder.val().exportStl("Const.stl")