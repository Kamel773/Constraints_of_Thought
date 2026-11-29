import cadquery as cq

# Dimensions
rect_length = 0.848067
rect_width = 0.197368
end1_diam = 0.157782
end2_diam = 0.196626
hole_diam = 0.094737
thickness = 0.03  # Arbitrary thickness for the extrusion

# Calculate positions for the two ends
half_length = rect_length / 2
half_width = rect_width / 2

# Center positions for two circles
end1_center = (-half_length, 0)
end2_center = (half_length, 0)

# Start sketching on the XY plane
result = (
    cq.Workplane("XY")
    # Draw central rectangle
    .rect(rect_length, rect_width)
    # Draw larger circle on left end
    .pushPoints([end1_center])
    .circle(end1_diam / 2)
    # Draw larger circle on right end
    .pushPoints([end2_center])
    .circle(end2_diam / 2)
    # Combine all into one profile
    .consolidateWires()
    # Extrude to thickness
    .extrude(thickness)
)

# Drill hole in smaller circle (left end)
result = result.faces('>Z').workplane(centerOption='CenterOfMass').pushPoints([end1_center]).hole(hole_diam)
# Drill hole in larger circle (right end)
result = result.faces('>Z').workplane(centerOption='CenterOfMass').pushPoints([end2_center]).hole(hole_diam)

# Export as STL
result.val().exportStl("ToT.stl")