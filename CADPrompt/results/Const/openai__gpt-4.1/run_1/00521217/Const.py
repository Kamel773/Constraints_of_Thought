import cadquery as cq

# Step 1: Define parameters for the main (large) cylinder
cyl1_diameter = 0.059646
cyl1_height = 0.750036

# Step 2: Create the main cylinder, base on XY plane
cylinder1 = (
    cq.Workplane("XY")
    .circle(cyl1_diameter / 2)
    .extrude(cyl1_height)
)

# Step 3: Define parameters for the smaller, longer cylinder
cyl2_diameter = cyl1_diameter / 2  # 0.029823
cyl2_height = 5 * cyl1_height      # 3.75018

# Step 4: Create the smaller cylinder, position it on the bottom face of the first cylinder
# The bottom face of cylinder1 is at Z=0, so we create it starting there
cylinder2 = (
    cq.Workplane("XY")
    .circle(cyl2_diameter / 2)
    .extrude(-cyl2_height)  # Extrude downward from the base
)

# Step 5: Fuse both cylinders into a single solid
solid = cylinder1.union(cylinder2)

# Export as STL
solid.val().exportStl("Const.stl")