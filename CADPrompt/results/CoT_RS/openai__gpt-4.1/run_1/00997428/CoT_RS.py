import cadquery as cq

# Parameters
d_outer = 0.503822  # Outer diameter of bucket
h_outer = 0.75      # Height of outer cylinder
d_inner = 0.426316  # Inner diameter for hollow
h_inner = 0.710526  # Depth of hollow (doesn't go all the way through)
rod_d = 0.05921     # Diameter of the handle rod
rod_l = 0.631579    # Length of the handle rod
margin_top = 0.049342  # Margin from top edge to rod center

# Step 1: Create the outer cylinder
bucket = cq.Workplane("XY").circle(d_outer / 2).extrude(h_outer)

# Step 2: Hollow out the cylinder (leave bottom thickness)
bucket = bucket.faces("<Z").workplane() \
    .circle(d_inner / 2).cutBlind(-h_inner)

# Step 3: Add the handle rod
# The rod passes through the bucket near the top, margin below the top surface
# The Z position is at (h_outer - margin_top)
rod_z = h_outer - margin_top
# Rod passes through X axis, centered, so we position it at z = rod_z
dx = 0  # Centered in X
dy = 0  # Centered in Y
rod = (cq.Workplane("YZ")
       .center(0, rod_z)
       .circle(rod_d / 2)
       .extrude(rod_l, both=True)
      )

# Step 4: Combine bucket and rod
result = bucket.union(rod)

# Export as STL
result.val().exportStl("CoT_RS.stl")