import cadquery as cq

# Parameters
length = 0.86802
width = 0.86802
extrude_height = 0.152284
semicircle_diameter = width
semicircle_radius = semicircle_diameter / 2

# The arc must be above the top edge of the square
# Start at right of top edge, end at left, center above by one radius
arc_start = (length/2, width/2)                # Right corner of top edge (x, y)
arc_end = (-length/2, width/2)                 # Left corner of top edge (x, y)
arc_center = (0, width/2 + semicircle_radius)  # Center above top edge by radius

profile = (
    cq.Workplane("XY")
    .moveTo(-length/2, -width/2)                # Bottom left
    .lineTo(length/2, -width/2)                 # Bottom right
    .lineTo(length/2, width/2)                  # Top right (arc start)
    .threePointArc(arc_center, arc_end)         # Draw semicircle from right to left, CCW
    .lineTo(-length/2, -width/2)                # Return to bottom left
    .close()                                    # Ensure closure
)

solid = profile.extrude(extrude_height)

solid.val().exportStl("Const.stl")