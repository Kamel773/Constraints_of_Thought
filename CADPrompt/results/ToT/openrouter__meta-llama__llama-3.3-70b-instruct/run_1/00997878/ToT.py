from cadquery import cq

cq = cq
# Sketch a rectangle with a length of 0.448905 units and a width of 0.75 units
rect = cq.Workplane("XY").rect(0.448905, 0.75)

# Create two symmetrical rectangular holes within the rectangle
holes = (
    cq.Workplane("XY")
    .rect(0.328467, 0.229927)
    .fillet(0.01)  # Add rounded corners
    .center(0.104015 + 0.328467 / 2, 0)  # Position the first hole
    .union(
        cq.Workplane("XY")
        .rect(0.328467, 0.229927)
        .fillet(0.01)  # Add rounded corners
        .center(-(0.104015 + 0.328467 / 2), 0)  # Position the second hole
    )
)

# Subtract the holes from the rectangle
sketch = rect.cut(holes)

# Extrude the sketch to a depth of 0.136861 units
result = sketch.extrude(0.136861)

# Save the output as an STL file
result.val().exportStl("ToT.stl")