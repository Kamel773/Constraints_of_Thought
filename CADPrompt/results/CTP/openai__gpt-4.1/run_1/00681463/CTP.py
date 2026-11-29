import cadquery as cq

# Create the box
result = cq.Workplane('XY').box(1.5, 0.004152, 0.720946)

# Fillet only if possible (check if any suitable edges exist)
# We need to make sure the fillet radius is not too large for the geometry, especially given one of the box dimensions is very small.
# Let's reduce the fillet radius to less than half the smallest dimension, or skip if no edges are found
fillet_radius = 0.001  # much less than 0.004152, to avoid 'command not done' error
edges = result.edges('|X')

if edges.size() > 0:
    result = edges.fillet(fillet_radius)

result.val().exportStl('CTP.stl')