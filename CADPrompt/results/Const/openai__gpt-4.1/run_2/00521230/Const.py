import cadquery as cq

# Parameters
d_cyl = 0.02262      # Cylinder diameter
h_cyl = 0.75         # Cylinder height
d_hole = 0.015476    # Hole diameter

# Hole Z positions (from bottom of cylinder)
z_hole1 = h_cyl - 0.004167   # Near top edge
z_hole2 = 0.06399            # Near bottom, closer to center
z_hole3 = 0.123228           # Near bottom, further than hole2

# Create the main cylinder, centered at origin (z=0 at bottom)
part = (
    cq.Workplane("XY")
    .circle(d_cyl/2)
    .extrude(h_cyl)
)

# Add holes (side holes perpendicular to Z, axis = X)
# All holes pass through the center (x=0, y=0), at respective z positions
for z_hole in [z_hole1, z_hole2, z_hole3]:
    # Move to proper Z, then make a workplane facing X ("YZ" plane),
    # then cut a hole through along X (perpendicular to Z axis)
    part = (
        part.workplane(offset=z_hole).transformed(rotate=(0,90,0))
        .hole(d_hole, depth=d_cyl*2)
    )

# Rotate final shape 90 deg about Y so cylinder axis is along X (optional orientation)
part = part.rotate((0,0,0), (0,1,0), 90)

# Export
part.val().exportStl("Const.stl")