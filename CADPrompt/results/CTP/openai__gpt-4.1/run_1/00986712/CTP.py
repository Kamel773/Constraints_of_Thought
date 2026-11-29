import cadquery as cq

length = 0.875
width = 0.15
height = 1.5
fillet_radius = 0.25
hole_diameter = 0.3
hole_radius = hole_diameter / 2
hole_padding = 0.25  # Use positive padding within rectangle

# Create the base rectangle and extrude
solid = cq.Workplane('XY').rect(length, width).extrude(height)

# Apply fillet to the vertical edges
# Fillet radius must be less than half the smallest feature (width or length)
max_fillet_radius = min(width, length) / 2 - 1e-5  # small epsilon
adjusted_fillet_radius = min(fillet_radius, max_fillet_radius)
solid = solid.edges('|Z').fillet(adjusted_fillet_radius)

# Define positions for the two holes, near each end along length
hole_positions = [
    (length / 2 - hole_padding, 0),
    (-(length / 2 - hole_padding), 0)
]

# Create the holes through the part
result = solid.faces('>Z').workplane().pushPoints(hole_positions).hole(hole_diameter, height)

# Export as STL
result.val().exportStl('CTP.stl')