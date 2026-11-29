import cadquery as cq

# Dimensions
upright_width = 0.416667  # Width of each vertical leg (columns)
horiz_width = 0.083333   # Width (thickness) of horizontal section
height = 0.475           # Extrude height (table 'height')
horiz_length = 1.0       # Length of horizontal section (you can adjust as needed)
leg_height = height      # Legs span the extrude height
hole_diameter = 0.1375   # Diameter of center hole

# Calculate total width of the 'U' (distance from outer edges of legs)
total_width = upright_width * 2 + horiz_length

# Create the 'U'-shaped sketch
result = (
    cq.Workplane("XY")
    # Draw left leg
    .rect(upright_width, leg_height, centered=[False, False]).translate((0, 0))
    # Draw right leg
    .rect(upright_width, leg_height, centered=[False, False]).translate((upright_width + horiz_length, 0))
    # Draw horizontal section (bottom of 'U')
    .rect(horiz_length, horiz_width, centered=[False, False]).translate((upright_width, 0))
    .combine()
    # Extrude the 'U' shape
    .extrude(height)
)

# Calculate the center of the horizontal surface (top of the inverted table)
hole_x = upright_width + horiz_length / 2
hole_y = horiz_width / 2  # The horizontal bar is at y=0, so center is at half its width
hole_z = height

# Position workplane at the top face, centered at the middle of the horizontal section
result = (
    result.faces('>Z').workplane(centerOption='CenterOfMass')
    .center(hole_x - total_width/2, hole_y - leg_height/2)
    .hole(hole_diameter)
)

# Export the result as STL
result.val().exportStl("CoT_RS.stl")