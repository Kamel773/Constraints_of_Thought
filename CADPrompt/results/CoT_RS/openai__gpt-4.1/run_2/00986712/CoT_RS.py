import cadquery as cq

# Parameters
total_length = 0.875
width = 0.15
height = 1.5
fillet_radius = 0.25
hole_diameter = 0.3
hole_padding = -0.639071  # Negative padding as specified

# Create and extrude base rectangle first
good_base = (
    cq.Workplane("XY")
    .rect(total_length, width)
    .extrude(height)
)

# Fillet can only be applied to edges, not vertices
dge_selector = '<X and ((<Y) or (>Y))'  # Edges at min X, both bottom and top
# But simplest is just to select the edges at min X:
filleted = (
    good_base.edges('<X').fillet(fillet_radius)
)

# Position holes near the filleted corners
hole_offset_x = -total_length/2 + hole_padding
hole_offset_y_1 = -width/2 + 0.05
hole_offset_y_2 =  width/2 - 0.05

result = (
    filleted.faces('>Z')
    .workplane(centerOption="CenterOfMass")
    .pushPoints([
        (hole_offset_x, hole_offset_y_1),
        (hole_offset_x, hole_offset_y_2)
    ])
    .hole(hole_diameter)
)

# Save as STL
result.val().exportStl("CoT_RS.stl")
