import cadquery as cq

# Parameters
length = 1.49973
width = 0.16071
semicircle_radius = width / 2  # 0.080355
extrude_height = 0.05357
hole_diameter = 0.080357

# Calculate key positions
half_length = length / 2
half_width = width / 2

# Create the 2D profile: rectangle with semi-circular ends
# Start sketching from the origin
sketch = (
    cq.Workplane("XY")
    # Draw the central rectangle
    .rect(length, width)
    # Add left semi-circle
    .moveTo(-half_length, 0)
    .radiusArc((-half_length, half_width), semicircle_radius)
    .radiusArc((-half_length, -half_width), semicircle_radius)
    .close()
    # Add right semi-circle
    .moveTo(half_length, 0)
    .radiusArc((half_length, -half_width), semicircle_radius)
    .radiusArc((half_length, half_width), semicircle_radius)
    .close()
)

# Extrude to make the 3D plate
plate = sketch.extrude(extrude_height)

# Hole positions: centers of left and right semi-circular ends
left_hole_center = (-half_length, 0)
right_hole_center = (half_length, 0)

# Create the two holes
result = (
    plate
    .faces('>Z')
    .workplane(centerOption='CenterOfMass')
    .pushPoints([left_hole_center, right_hole_center])
    .hole(hole_diameter)
)

# Export as STL
result.val().exportStl("Const.stl")