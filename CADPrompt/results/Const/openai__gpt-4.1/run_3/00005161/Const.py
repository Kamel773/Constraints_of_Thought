import cadquery as cq

# Step 1: Create the first cylinder (base)
cylinder1_diameter = 0.38527
cylinder1_height = 0.256849
cylinder1 = cq.Workplane("XY").circle(cylinder1_diameter / 2).extrude(cylinder1_height)

# Step 2: Create the second, smaller but taller cylinder
cylinder2_diameter = 0.256849
cylinder2_height = 0.493151
# The base of cylinder2 is positioned to coincide with the center of the base of cylinder1
cylinder2 = (
    cq.Workplane("XY")
    .circle(cylinder2_diameter / 2)
    .extrude(cylinder2_height)
    .translate((0, 0, 0))  # base at Z=0, same as cylinder1 base
)

# Step 3: Combine both cylinders
# Because both are created at the same base (Z=0), and are concentric, we just union them
result = cylinder1.union(cylinder2)

# Export the result
result.val().exportStl("Const.stl")