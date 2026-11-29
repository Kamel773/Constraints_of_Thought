import cadquery as cq

# Parameters
d_outer = 0.503822  # Outer diameter
h_outer = 0.75      # Cylinder height
d_inner = 0.426316  # Inner diameter (for hollow)
h_inner = 0.710526  # Hollow depth
rod_d = 0.05921     # Rod diameter
rod_len = 0.631579  # Rod length
margin_top = 0.049342  # Margin from top to rod center

# Step 1: Outer cylinder (bucket)
bucket = cq.Workplane("XY").circle(d_outer/2).extrude(h_outer)

# Step 2: Hollow inside (not through the bottom)
bucket = bucket.faces("<Z").workplane().circle(d_inner/2).extrude(-h_inner)

# Step 3: Rod placement
# The rod passes through the bucket horizontally (X axis), near the top
rod_z = h_outer - margin_top  # Center of rod along Z, from bottom
rod = (
    cq.Workplane("YZ")
    .workplane(offset=rod_z)
    .center(0, 0)
    .circle(rod_d/2)
    .extrude(rod_len, both=True)
)

# Combine bucket and rod
result = bucket.union(rod.translate((0, 0, 0)))

# Export as STL
result.val().exportStl("CoT.stl")
