import cadquery as cq

# Parameters
col_width = 0.416667      # Width of each vertical column
cross_width = 0.083333    # Width of the horizontal section
u_height = 0.475          # Height to extrude
hole_diameter = 0.1375    # Diameter of the hole

# Derived dimensions
outer_width = 2 * col_width + cross_width
u_vertical_height = u_height

# Create the outer rectangle (enclosing the entire 'U')
# First, make the big rectangle as a solid
result = (
    cq.Workplane("XY")
    .rect(outer_width, u_vertical_height)
    .extrude(u_height)
)

# Cut away the center to form the 'U':
# The inner rectangle to subtract
inner_width = cross_width
inner_height = u_vertical_height - col_width  # Only cut up to the top of the columns

# The inner rectangle needs to be positioned so the bottom aligns with the bottom of the outer rectangle
# So, the centerY = (col_width/2)
result = (
    result.faces('>Z').workplane(origin=(0, col_width/2, u_height))
    .rect(inner_width, inner_height)
    .cutBlind(-u_height)
)

# Calculate the Y position of the horizontal section's center
horizontal_y = -(u_vertical_height/2) + (col_width/2)

# Drill the hole from the top face (Z = u_height), at X=0, Y=horizontal_y
result = (
    result.faces('>Z').workplane(centerOption="CenterOfMass")
    .center(0, horizontal_y)
    .hole(hole_diameter)
)

# Export the STL
result.val().exportStl("MCTS.stl")