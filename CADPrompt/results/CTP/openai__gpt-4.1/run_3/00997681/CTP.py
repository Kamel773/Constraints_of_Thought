import cadquery as cq

length = 0.058594
width = 0.75
height = 0.216797
fillet_radius = height - 0.1875

# Define rectangle points
pts = [(-length/2, -width/2), (length/2, -width/2), (length/2, width/2), (-length/2, width/2)]
# Indices of corners to fillet
fillet_idxs = [0, 3]

# Make the profile
wp = cq.Workplane('XY').polyline(pts).close()

# Apply fillet to desired corners by picking them by index
# Get all vertices as a list
all_vertices = wp.vertices().vals()
# Select only the vertices at the specified indices
vertices_to_fillet = [all_vertices[i] for i in fillet_idxs]
wp = wp.faces().workplane()  # Ensure we're on the correct face
wp = wp.vertices(lambda v: v in vertices_to_fillet).fillet(fillet_radius)

result = wp.extrude(height)

result.val().exportStl("CTP.stl")