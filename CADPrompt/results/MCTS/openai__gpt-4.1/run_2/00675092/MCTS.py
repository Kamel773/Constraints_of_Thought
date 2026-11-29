import cadquery as cq

# Step 1: Sketch a right triangle with base=0.75, height=0.75 on the ZX plane, base along Z, height along X, origin at (0,0,0)
triangle_pts = [
    (0, 0),              # (Z=0, X=0)
    (0.75, 0),           # (Z=0.75, X=0)
    (0, 0.75)            # (Z=0, X=0.75)
]

# CadQuery's workplane origin is (0,0), so we sketch in the ZX plane
tri = (
    cq.Workplane("XZ")
    .polyline(triangle_pts)
    .close()
)

# Step 2: Extrude the triangle along Y by 0.03 units
prism = tri.extrude(0.03, both=False)

# Step 3: Translate along Y to center the prism about Y=0 (thickness is 0.03, so shift by -0.03/2)
prism = prism.translate((0, -0.03/2, 0))

# Export as STL
prism.val().exportStl("MCTS.stl")