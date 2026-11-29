import cadquery as cq

# Parameters
main_length = 0.636792
main_width = 0.56638
extrude_height = 0.099057
tab_extra = 0.113207
tab_length = main_length + 2 * tab_extra  # 0.636792 + 2*0.113207
												   # = 0.863206
												   
tab_width = 0.141509
hole_diameter = 0.318396

# For positioning
total_width = main_width + 2 * tab_width  # Full height of the piece including tabs

# Start a 2D workplane
wp = cq.Workplane("XY")

# Main rectangle, centered
main_rect = wp.rect(main_length, main_width)

# Top tab: centered horizontally, attached to top edge
top_tab_center_y = (main_width / 2) + (tab_width / 2)
top_tab = wp.moveTo(0, top_tab_center_y).rect(tab_length, tab_width)

# Bottom tab: centered horizontally, attached to bottom edge
bottom_tab_center_y = -((main_width / 2) + (tab_width / 2))
bottom_tab = wp.moveTo(0, bottom_tab_center_y).rect(tab_length, tab_width)

# Combine all rectangles into a single profile
profile = (
    cq.Workplane("XY")
    .rect(main_length, main_width)
    .moveTo(0, top_tab_center_y).rect(tab_length, tab_width)
    .moveTo(0, bottom_tab_center_y).rect(tab_length, tab_width)
)

# Extrude the profile
solid = profile.extrude(extrude_height)

# Cut a circular hole through the center
solid = solid.faces('>Z').workplane(centerOption='CenterOfBoundBox').hole(hole_diameter)

# Export the result
solid.val().exportStl("Const.stl")