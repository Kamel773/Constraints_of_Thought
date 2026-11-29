import cadquery as cq

# Parameters
outer_diameter = 0.75
inner_diameter = 0.3125
height = 1.5

# Step 1: Create the outer solid cylinder (initially along Z)
outer_cylinder = (
    cq.Workplane("XY")
    .circle(outer_diameter / 2)
    .extrude(height)
)

# Step 2: Rotate the cylinder to orient it horizontally along the X axis
outer_cylinder = outer_cylinder.rotate((0, 0, 0), (0, 1, 0), 90)

# Step 3: Create the inner (hole) cylinder, concentric and aligned with the X axis
inner_cylinder = (
    cq.Workplane("XY")
    .circle(inner_diameter / 2)
    .extrude(height)
    .rotate((0, 0, 0), (0, 1, 0), 90)
)

# Step 4: Hollow the object by subtracting the inner cylinder from the outer
hollow_cylinder = outer_cylinder.cut(inner_cylinder)

# Export the result as STL
hollow_cylinder.val().exportStl("Const.stl")