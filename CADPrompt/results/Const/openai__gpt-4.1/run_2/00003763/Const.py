import cadquery as cq

# Dimensions (all in consistent units)
height1 = 0.248985  # Cylinder 1 height
height2 = 0.220645  # Cylinder 2 height
height3 = 0.070261  # Cylinder 3 height
diam1 = 0.192096  # Cylinder 1 diameter
diam2 = 0.13302   # Cylinder 2 diameter
diam3 = 0.250707  # Cylinder 3 diameter
hole_diam = 0.098666
hole_height = height1 + height2 + height3  # 0.539891

# STEP 1: Create the first cylinder (main body)
cyl1 = cq.Workplane("XY").circle(diam1/2).extrude(height1)

# STEP 2: Create the second, smaller cylinder attached concentrically to the base of the first cylinder
# The base of cylinder 2 aligns with the base of cylinder 1 (Z=0)
cyl2 = cq.Workplane("XY").circle(diam2/2).extrude(height2)

# STEP 3: Create the third, larger cylinder attached to the far end of the second cylinder
# The base of cylinder 3 aligns with the top of cylinder 2 (Z = height2)
cyl3 = (
    cq.Workplane("XY")
    .workplane(offset=height2)
    .circle(diam3/2)
    .extrude(height3)
)

# STEP 4: Combine the three cylinders into an assembly
assembly = cyl1.union(cyl2).union(cyl3)

# STEP 5: Create and subtract the central through-hole
# The through-hole is centered on the assembly and spans the total height
hole = (
    cq.Workplane("XY")
    .circle(hole_diam/2)
    .extrude(hole_height)
)

final = assembly.cut(hole)

# Export the result
final.val().exportStl("Const.stl")