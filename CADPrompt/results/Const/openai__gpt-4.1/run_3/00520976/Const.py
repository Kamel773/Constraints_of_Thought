import cadquery as cq

# Step 1: Sketch base square in X-Y plane at origin
base_width = 0.75
base_height = 0.75
base = (
    cq.Workplane("XY")
    .rect(base_width, base_height)
)

# Step 2: Extrude base square along Z-axis to height 0.25 units
base_extruded = base.extrude(0.25)

# Step 3: Sketch smaller square at top-right corner
small_width = 0.15
small_height = 0.15
# The origin of the small square should be at (base_width - small_width, base_height - small_height)
small_origin_x = base_width - small_width
small_origin_y = base_height - small_height

# Move to the top face, then to the correct position
sm_cut = (
    base_extruded.faces(" >Z")
    .workplane(centerOption="CenterOfMass")
    .transformed(offset=(small_origin_x - base_width/2, small_origin_y - base_height/2, 0))
    .rect(small_width, small_height)
    .cutBlind(-0.5)
)

# Save to STL
sm_cut.val().exportStl("Const.stl")