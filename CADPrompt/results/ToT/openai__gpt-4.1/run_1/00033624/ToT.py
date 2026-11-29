import cadquery as cq

# Dimensions
length = 0.21429
width = 0.75
height = 0.21429
hole_diameter = 0.05371
padding = 0.048699

# Create the base rectangle (box)
model = (
    cq.Workplane("XY")
    .box(length, width, height)
)

# Calculate hole positions along X-axis
hole_x_offset = (length / 2) - padding
hole_positions = [
    (-hole_x_offset, 0),  # Near one end
    (hole_x_offset, 0)    # Near the other end
]

# Drill the holes through the height (Z axis)
for x, y in hole_positions:
    model = (
        model.faces("+Z")
        .workplane(centerOption="CenterOfMass")
        .pushPoints([(x, y)])
        .hole(hole_diameter, height)
    )

# Export as STL
model.val().exportStl("ToT.stl")