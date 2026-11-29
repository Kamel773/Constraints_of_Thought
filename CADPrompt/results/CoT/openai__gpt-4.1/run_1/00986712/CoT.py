import cadquery as cq

# Parameters
total_length = 0.875
width = 0.15
height = 1.5
fillet_radius = 0.25
hole_diameter = 0.3
padding = -0.639071

# Create base rectangle and immediately extrude to get a solid (needed for fillet)
result = (
    cq.Workplane("XY")
    .rect(total_length, width)
    .extrude(height)
)

# Fillet two corners on the same long edge (the top edge: left and right corners)
# Top edge is at Y = width/2
# Vertices indices for a rectangle are 0: bl, 1: br, 2: tr, 3: tl, but let's use .vertices() with a filter for Y > 0 (top)
result = result.vertices("|Y").fillet(fillet_radius)

# Calculate hole positions
hole_y = (width/2) + padding
hole_x1 = -(total_length/2) + padding
hole_x2 = +(total_length/2) + padding

# Create the two holes on the top face
result = (
    result.faces('>Z')
    .workplane()
    .pushPoints([(hole_x1, hole_y), (hole_x2, hole_y)])
    .hole(hole_diameter)
)

# Export STL
result.val().exportStl("CoT.stl")
