import cadquery as cq

upright_width = 0.416667
horizontal_width = 0.083333
height = 0.475
hole_diameter = 0.1375

# Set up 'U' shape dimensions
# Let's assume the 'U' shape is symmetric around X and centered at (0,0)
# Define overall width and height for the "U"
leg_height = height  # Extrusion height
leg_length = 1.0     # Arbitrary leg height for the 2D sketch (not extrusion!)
span = 1.0           # Span (distance between outer faces of uprights)

# The vertical legs are upright_width wide and leg_length tall
# The horizontal section is horizontal_width tall and connects the two legs at the bottom
# We'll build the profile using lines

# Start sketching at bottom left of left leg
s = cq.Workplane("XY")
s = s.moveTo(-span/2, 0)
s = s.lineTo(-span/2, leg_length)
s = s.lineTo(-span/2 + upright_width, leg_length)
s = s.lineTo(-span/2 + upright_width, horizontal_width)
s = s.lineTo(span/2 - upright_width, horizontal_width)
s = s.lineTo(span/2 - upright_width, leg_length)
s = s.lineTo(span/2, leg_length)
s = s.lineTo(span/2, 0)
s = s.close()

body = s.extrude(height)

# Add the hole at the center of the horizontal surface of the table (the bottom face in model coordinates)
# The horizontal surface is at y = horizontal_width, and the center is at x=0
# Because the 'table' is upside down, the horizontal surface is at the bottom of the extrusion
face_center_z = height/2  # The center of the solid's Z
hole_face_z = -height/2   # The bottom face's Z in local coordinates

# Select the bottom face (the 'horizontal surface' of the 'table') centered at (0, horizontal_width/2, -height/2)
result = body.faces("<Z").workplane(centerOption="CenterOfBoundBox").hole(hole_diameter)

result.val().exportStl("MCTS_with_CoT.stl")