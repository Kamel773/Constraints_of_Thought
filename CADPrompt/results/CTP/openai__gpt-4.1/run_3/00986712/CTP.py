import cadquery as cq

length = 0.875
width = 0.15
height = 1.5
fillet_radius = 0.25
hole_diameter = 0.3
hole_offset = -0.639071

# Create base rectangle and extrude first
result = cq.Workplane('XY').rect(length, width).extrude(height)

# Function to select only the two top vertical edges for fillet
# We use .edges() with a string selector which is supported
#   '>|Z' means edges on the top face in +Z direction
#   '|X' means edges parallel to X axis (vertical sides)
# But for vertical edges parallel to Z, '.edges("|Z and >X")' selects vertical edges at +X side, '.edges("|Z and <X")' at -X side
# But we want vertical edges at X=length/2 and Y=±width/2
# It's easier to select all vertical edges |Z then filter by x and y

# Gather all vertical edges (parallel to Z)
vertical_edges = result.edges('|Z')

# Filter only those at X = length/2 and Y = ±width/2
edges_to_fillet = vertical_edges.filter(
    lambda e: (
        round(e.startPoint().x, 6) == round(length/2, 6) and
        round(e.endPoint().x, 6) == round(length/2, 6) and
        (
            (round(e.startPoint().y, 6) == round(width/2, 6) and round(e.endPoint().y, 6) == round(width/2, 6)) or
            (round(e.startPoint().y, 6) == round(-width/2, 6) and round(e.endPoint().y, 6) == round(-width/2, 6))
        )
    )
)

result = edges_to_fillet.fillet(fillet_radius)

# Add holes on top face
hole_centers = [
    (length/2 + hole_offset, width/2 + hole_offset),
    (length/2 + hole_offset, -width/2 + hole_offset)
]

result = result.faces('>Z').workplane().pushPoints(hole_centers).hole(hole_diameter)

# Export
result.val().exportStl('CTP.stl')