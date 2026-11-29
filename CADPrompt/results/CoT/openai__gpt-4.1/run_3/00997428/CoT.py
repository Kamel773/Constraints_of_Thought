import cadquery as cq

# Parameters
outer_dia = 0.503822
outer_radius = outer_dia / 2
height = 0.75
inner_dia = 0.426316
inner_radius = inner_dia / 2
hollow_depth = 0.710526
rod_dia = 0.05921
rod_radius = rod_dia / 2
rod_length = 0.631579
margin_top = 0.049342

# 1. Create the outer cylinder (bucket shape)
bucket = (
    cq.Workplane("XY")
    .circle(outer_radius)
    .extrude(height)
)

# 2. Hollow out the inside (not through)
bucket = (
    bucket.faces("<Z")
    .workplane()
    .circle(inner_radius)
    .cutBlind(-hollow_depth)
)

# 3. Create the horizontal handle rod
# The rod should be positioned near the top, with margin from the top edge
y_rod = 0  # passes through the center in Y
top_face_z = height
rod_center_z = top_face_z - margin_top - rod_radius  # rod center position from base
# Rod passes through X from side to side, so center at X=0, Y=0, Z=rod_center_z
rod = (
    cq.Workplane("YZ")
    .center(0, rod_center_z)
    .circle(rod_radius)
    .extrude(rod_length)
)
# Center rod along X axis, so shift by -rod_length/2
rod = rod.translate((-(rod_length/2), 0, 0))

# 4. Combine bucket and rod
result = bucket.union(rod)

# 5. Export to STL
result.val().exportStl("CoT.stl")