import cadquery as cq

# Dimensions
a = 0.32592  # Side length of square and triangle's right-angle sides
height = 0.023387  # Extrusion height

# Create the base square
sketch = (
    cq.Workplane("XY")
    .moveTo(0, 0)
    .lineTo(a, 0)
    .lineTo(a, a)
    .lineTo(0, a)
    .close()
)

# Attach a right triangle to the top of the square
# The base of the triangle will align with the top edge of the square
# Triangle points: (0, a), (a, a), (a, a + a)
sketch = (
    sketch
    .moveTo(0, a)  # start at left top corner of square
    .lineTo(a, a)  # move to right top corner of square
    .lineTo(a, a + a)  # up by a
    .close()
)

# Extrude the profile
result = sketch.extrude(height)

# Export to STL
result.val().exportStl("ToT.stl")