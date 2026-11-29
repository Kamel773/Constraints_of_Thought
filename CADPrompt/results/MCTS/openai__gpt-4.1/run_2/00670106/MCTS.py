import cadquery as cq

# Step 1: Create a cylinder (aligned with Z axis by default), centered at the origin
cyl = (
    cq.Workplane("XY")
    .circle(1.5/2)
    .extrude(0.440903, both=True)
)

# Step 2: Rotate the cylinder 90 degrees about Y to align its axis with X
cyl = cyl.rotate((0,0,0), (0,1,0), 90)

# Step 3: The center remains at the origin after rotation

# Export as STL
cyl.val().exportStl("MCTS.stl")