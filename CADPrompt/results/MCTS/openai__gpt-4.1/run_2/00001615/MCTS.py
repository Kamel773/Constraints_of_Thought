import cadquery as cq

# Cylinder parameters
cyl_height = 1.5
cyl_diameter = 0.6
cyl_radius = cyl_diameter / 2

# Rectangle cut parameters
rect_length = 0.235           # along X ("length" in description)
rect_width = cyl_diameter     # along Y (covers the cylinder width)
rect_cut_depth = 0.292       # how far to cut downward

# Create the main cylinder
result = cq.Workplane("XY").circle(cyl_radius).extrude(cyl_height)

# Create the cutting rectangle on the top face, centered on the cylinder axis
# The rectangle is extruded downward (negative Z), starting at the top face of the cylinder
cut = (
    cq.Workplane("XY")
    .workplane(offset=cyl_height)  # Move to the top face
    .rect(rect_length, rect_width, centered=True)
    .extrude(-rect_cut_depth)
)

# Subtract the cut from the cylinder
result = result.cut(cut)

# Export as STL
result.val().exportStl("MCTS.stl")