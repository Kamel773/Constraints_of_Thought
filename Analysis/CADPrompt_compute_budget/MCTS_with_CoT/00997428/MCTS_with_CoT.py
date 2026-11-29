import cadquery as cq

# Parameters
d_outer = 0.503822
h_cyl = 0.75
d_inner = 0.426316
h_hollow = 0.710526
d_rod = 0.05921
l_rod = 0.631579
rod_top_margin = 0.049342

# Outer cylinder (bucket body)
result = cq.Workplane("XY").circle(d_outer / 2).extrude(h_cyl)

# Hollow out the inside (bucket cavity)
result = result.faces("<Z").workplane().circle(d_inner / 2).cutBlind(-h_hollow)

# Rod positioning: passes through both sides, near the top
rod_center_z = h_cyl - rod_top_margin - d_rod / 2
rod_offset = 0  # Rod passes through origin in Y direction

# Place the rod along the X axis (horizontal), centered in Y, at the correct Z
rod = (
    cq.Workplane("XZ")
    .workplane(offset=rod_center_z)
    .center(0, 0)
    .circle(d_rod / 2)
    .extrude(l_rod, both=True)
)

# Combine bucket and rod
result = result.union(rod)

# Export to STL
result.val().exportStl("MCTS_with_CoT.stl")