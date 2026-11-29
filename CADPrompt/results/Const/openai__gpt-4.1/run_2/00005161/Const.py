import cadquery as cq

# Parameters
cylinder_1_diameter = 0.38527
cylinder_1_height = 0.256849
cylinder_2_diameter = 0.256849
cylinder_2_height = 0.493151

# Step 1 & 2: Create the first cylinder, base on XY plane
cylinder_1 = (
    cq.Workplane("XY")
    .circle(cylinder_1_diameter / 2)
    .extrude(cylinder_1_height)
)

# Step 3: Create the second cylinder (smaller diameter, larger height)
# Step 4: Position its base concentric and attached to the center of the first cylinder's base
# Since both bases are on the XY plane and at the origin, just union the next cylinder at the same position
cylinder_2 = (
    cq.Workplane("XY")
    .circle(cylinder_2_diameter / 2)
    .extrude(cylinder_2_height)
)

# Combine both cylinders
result = cylinder_1.union(cylinder_2)

# Export to STL
result.val().exportStl("Const.stl")