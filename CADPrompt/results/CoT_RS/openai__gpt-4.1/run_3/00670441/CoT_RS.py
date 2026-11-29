import cadquery as cq
import math

# Parameters
oct_side = 1.00328
height = 0.271665
rot_z_deg = 22.4
rot_x_deg = -90
translate_vec = (-0.176576, 0, 0.286546)

# Calculate radius of circumscribed circle for regular octagon
# side = 2 * R * sin(pi/8) => R = side / (2 * sin(pi/8))
radius = oct_side / (2 * math.sin(math.pi / 8))

# Create the octagon profile
result = (
    cq.Workplane("XY")
    .polygon(8, 2*radius)
    .extrude(height)
    .rotate((0,0,0), (0,0,1), rot_z_deg)
    .rotate((0,0,0), (1,0,0), rot_x_deg)
    .translate(translate_vec)
)

# Export to STL
result.val().exportStl("CoT_RS.stl")