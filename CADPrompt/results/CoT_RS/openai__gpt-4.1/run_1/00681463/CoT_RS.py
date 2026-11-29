import cadquery as cq

# Dimensions
length = 1.5
width = 0.004152
height = 0.720946
fillet_radius = 0.077855

# Create the base box
result = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# Fillet the edges along the length (edges parallel to Z at X==+/-length/2)
# Selector syntax in CadQuery does not use '=' for comparison. For positions, use '@' for near comparison.
# Select edges parallel to Z at X == +length/2 and X == -length/2:
selector = f'|Z and @X=={length/2:.6f} |Z and @X=={-length/2:.6f}'
result = result.edges(selector).fillet(fillet_radius)

# Export to STL
result.val().exportStl("CoT_RS.stl")
