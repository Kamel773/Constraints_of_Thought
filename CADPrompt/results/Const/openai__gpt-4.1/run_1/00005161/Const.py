import cadquery as cq

# Parameters
cylinder1_diameter = 0.38527
cylinder1_height = 0.256849
cylinder2_diameter = 0.256849
cylinder2_height = 0.493151

# Step 1 & 2: Create the first cylinder (base) on XY plane
cylinder1 = (
    cq.Workplane("XY")
    .circle(cylinder1_diameter / 2)
    .extrude(cylinder1_height)
)

# Step 3, 4 & 5: Create the second cylinder, align and position it
# Since both bases must be coplanar and concentric, we build it at the same origin
cylinder2 = (
    cq.Workplane("XY")
    .circle(cylinder2_diameter / 2)
    .extrude(cylinder2_height)
)

# Combine both cylinders together
result = cylinder1.union(cylinder2)

# Export the result as STL
result.val().exportStl("Const.stl")