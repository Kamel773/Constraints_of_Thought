import cadquery as cq

# Parameters
upright_width = 0.416667
horizontal_width = 0.083333
height = 0.475
hole_diameter = 0.1375

# Overall dimensions for the 'U' shape
leg_height = height  # Legs extrude the full height
horiz_length = 1.0   # Define the total width (x) of the table
leg_spacing = 0.5    # Distance between the inner faces of the legs (y-direction)

# Calculate the overall U shape outer dimensions
total_width = horiz_length
leg_outer_height = leg_height

# Calculate the positions of the legs
y_offset = (leg_spacing + upright_width) / 2

# Create the 'U'-shaped profile as a wire
u_profile = (
    cq.Workplane("XY")
    .moveTo(-total_width/2, -leg_outer_height/2)
    .lineTo(-total_width/2, leg_outer_height/2)
    .lineTo(-total_width/2 + upright_width, leg_outer_height/2)
    .lineTo(-total_width/2 + upright_width, -horizontal_width/2)
    .lineTo(total_width/2 - upright_width, -horizontal_width/2)
    .lineTo(total_width/2 - upright_width, leg_outer_height/2)
    .lineTo(total_width/2, leg_outer_height/2)
    .lineTo(total_width/2, -leg_outer_height/2)
    .lineTo(total_width/2 - upright_width, -leg_outer_height/2)
    .lineTo(total_width/2 - upright_width, horizontal_width/2)
    .lineTo(-total_width/2 + upright_width, horizontal_width/2)
    .lineTo(-total_width/2 + upright_width, -leg_outer_height/2)
    .close()
)

# Extrude the profile
inverted_table = u_profile.extrude(height)

# Create the hole on the horizontal (underside) face at the center
hole_plane_z = height - horizontal_width/2  # Top face of the horizontal bar
inverted_table = (
    inverted_table.faces('>Z').workplane(centerOption='CenterOfBoundBox')
    .hole(hole_diameter)
)

# Export to STL
inverted_table.val().exportStl("CoT_RS.stl")
