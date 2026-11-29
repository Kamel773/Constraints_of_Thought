import cadquery as cq

# Parameters
dim_x = 0.668421  # length
dim_y = 0.334211  # width
height = 0.668421  # extrusion height
circle_d = 0.2625  # circle diameter

# Start a new workplane at the origin
result = (
    cq.Workplane('XY')
    # Draw the square block
    .rect(dim_x, dim_y)
    # Extrude to the required height
    .extrude(height)
    # Cut the circle at the top-right corner
    .faces('>Z').workplane()
    .pushPoints([(dim_x/2, dim_y/2)])
    .circle(circle_d / 2)
    .cutThruAll()
)

# Export to STL
result.val().exportStl("CoT.stl")