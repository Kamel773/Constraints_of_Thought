import cadquery as cq

# Parameters
rect_length = 0.848067
rect_width = 0.197368
extrude_thickness = 0.06  # Arbitrary thickness for the wrench
end1_diameter = 0.157782  # Smaller end
end2_diameter = 0.196626  # Larger end
hole_diameter = 0.094737

# Calculate positions for the circle centers
half_length = rect_length / 2

# Start with a 2D sketch
sketch = (
    cq.Workplane("XY")
    # Draw rectangle (centered at origin, but will be blended with circles)
    .rect(rect_length, rect_width)
    # Add circle for end 1 (smaller)
    .pushPoints([(-half_length, 0)])
    .circle(end1_diameter/2)
    # Add circle for end 2 (larger)
    .pushPoints([(half_length, 0)])
    .circle(end2_diameter/2)
)

# The .union() method does not exist for Workplane sketches. Instead, use .combine() during extrude or rely on how CQ handles 2D compound wires.
# Extrude the 2D profile to make it 3D
wrench = sketch.extrude(extrude_thickness)

# Drill holes in each end
wrench = (
    wrench
    # Hole at end 1 (smaller end)
    .faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .pushPoints([(-half_length, 0)])
    .hole(hole_diameter)
    # Hole at end 2 (larger end)
    .faces("<Z")
    .workplane(centerOption="CenterOfMass")
    .pushPoints([(half_length, 0)])
    .hole(hole_diameter)
)

# Export to STL
wrench.val().exportStl("CoT.stl")
