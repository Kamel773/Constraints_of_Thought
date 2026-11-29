import cadquery as cq

# Parameters
t_length = 0.75      # length of the rectangle
w_width = 0.4        # width of the rectangle
h_height = 0.2375    # height of the extrusion
hole_dia = 0.11875   # diameter of the hole

# Create base rectangle, extrude
result = (
    cq.Workplane("XY")
    .rect(t_length, w_width)
    .extrude(h_height)
)

# Add central hole
result = (
    result.faces('>Z').workplane(centerOption='CenterOfMass')
    .hole(hole_dia)
)

# Export as STL
result.val().exportStl("ToT.stl")