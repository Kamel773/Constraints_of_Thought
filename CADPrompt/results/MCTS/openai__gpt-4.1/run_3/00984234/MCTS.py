import cadquery as cq

# Parameters
total_length = 0.982759
total_width = 0.124138
cut_length = 0.444828
cut_width = total_width
extrude_height = 0.827586
height_offset = 0.077586

# Start a new 2D sketch on XY plane
wp = cq.Workplane("XY")

# Draw the main rectangle (outer profile)
wp = wp.rect(total_length, total_width)

# Draw bottom left cutout rectangle (as a hole)
bl_x = -(total_length / 2) + (cut_length / 2)
bl_y = -(total_width / 2) + (cut_width / 2)
wp = wp.pushPoints([(bl_x, bl_y)]).rect(cut_length, cut_width)

# Draw bottom right cutout rectangle (as a hole)
br_x = (total_length / 2) - (cut_length / 2)
br_y = -(total_width / 2) + (cut_width / 2)
wp = wp.pushPoints([(br_x, br_y)]).rect(cut_length, cut_width)

# Extrude the 2D profile to the specified height
solid = wp.extrude(extrude_height)

# Translate the solid in Z to apply the height offset
solid = solid.translate((0, 0, height_offset))

# Export the result as STL
solid.val().exportStl("MCTS.stl")