import cadquery as cq

length = 0.058594
width = 0.75
height = 0.216797
fillet_radius = height - 0.1875

# Ensure fillet radius is positive and small enough for geometry
smallest_dim = min(length, width, height)
if fillet_radius <= 0 or fillet_radius >= smallest_dim / 2:
    fillet_radius = smallest_dim / 10  # Default to a safe small value

# Create the rectangle and fillet only vertical edges
r = (
    cq.Workplane('XY')
    .rect(length, width)
    .extrude(height)
)

# Only fillet if there are edges to fillet and radius is valid
edges = r.edges('|Z')
if not edges.size() == 0 and fillet_radius > 0:
    r = edges.fillet(fillet_radius)

# Export to STL
r.val().exportStl('CoV.stl')

result = r