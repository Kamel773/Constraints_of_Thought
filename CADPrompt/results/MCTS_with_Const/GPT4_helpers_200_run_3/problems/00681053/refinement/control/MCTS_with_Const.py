import cadquery as cq
import math

length = 0.46077
width = 0.75
height = 0.048077
angle_deg = 140  # Obtuse angle between the 'pages'
angle_rad = math.radians(angle_deg)
half_angle = angle_rad / 2

# The 'spine' of the book is along the X axis at y=0, z=0
# We'll make one page on one side, and the other page on the other side, both attached at y=0
# Each page will be rotated away from the XY plane by half the full open angle, in opposite directions

# Center of each page is offset by (0, width/2, height/2) from the spine
# But after rotation, the centers move appropriately

def make_page(rotation_deg, y_sign):
    # Start with rectangle centered at origin (spine at y = -width/2)
    w = (
        cq.Workplane("XY")
        .rect(length, width)
        .extrude(height)
    )
    # Move so the spine edge is at y=0
    w = w.translate((0, width/2, height/2))
    # Rotate about the X axis along the spine
    w = w.rotate((0,0,0), (1,0,0), y_sign * rotation_deg)
    return w

page1 = make_page((180 - angle_deg) / 2, 1)
page2 = make_page((180 - angle_deg) / 2, -1)

# Fuse the two pages into a single solid
result = page1.union(page2)

result.val().exportStl("MCTS_with_Const.stl")
