import cadquery as cq

# Parameters
d_outer = 0.503822  # Outer diameter
h_outer = 0.75      # Total height
d_inner = 0.426316  # Inner diameter
h_inner = 0.710526  # Inner hollow height
rod_d = 0.05921     # Rod diameter
rod_len = 0.631579  # Rod length
rod_top_margin = 0.049342  # Margin from top edge to rod center

# 1. Create the outer cylinder (bucket)
bucket = cq.Workplane('XY').circle(d_outer / 2).extrude(h_outer)

# 2. Hollow out the cylinder, but not all the way through (make a bucket)
bucket = bucket.faces('>Z').workplane().circle(d_inner / 2).extrude(-h_inner)

# 3. Create the handle (rod)
rod_y = (h_outer / 2) - (rod_top_margin + rod_d / 2)  # Distance from center up to rod center
rod = (
    cq.Workplane('XZ')
    .center(0, h_outer - rod_top_margin - rod_d / 2)
    .circle(rod_d / 2)
    .extrude(rod_len, both=True)
)

# Move rod so that it passes through the bucket's X axis, at correct height
rod = rod.translate((0, 0, 0))  # Already positioned with .center above

# 4. Combine bucket and rod
assembly = bucket.union(rod)

# 5. Export as STL
assembly.val().exportStl("ToT.stl")