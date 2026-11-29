import cadquery as cq

# Dimensions
data = {
    'length': 1.5,         # X
    'width': 0.52105,      # Y
    'height': 0.15789,     # Z
    'offset': 0.067116
}
# Calculate semi-circle diameter
diameter = (data['length'] / 2) + 2 * data['offset']  # ~1.701232
radius = diameter / 2

# 1. Create the rectangular prism
box = cq.Workplane('XY').box(data['length'], data['width'], data['height'])

# 2. Create the semi-circular cutout profile
# The semi-circle needs to be positioned at the center of one of the long (length) faces.
# We'll use one of the side faces (Y = +width/2)
# Draw the semi-circle centered horizontally on the face, bottom aligned with the box center in Z

# The semi-circle will be extruded through the height (Z) of the box.
# So, we create the semi-circle profile on the Y = +width/2 face.

# Center of the semi-circle along X: 0 (centered on the face)
# Center of the semi-circle along Z: 0 (centered vertically)

semi_circ_sketch = (
    cq.Workplane('YZ', origin=(data['length']/2, data['width']/2, 0))
    .center(-data['length']/2, 0)  # Move to (0,0) in XZ of the face
    .moveTo(0, 0)
    .radiusArc((radius, 0), radius)
    .lineTo(-radius, 0)
    .close()
)
# Extrude the semi-circle through the box thickness (negative X direction)
cutout = semi_circ_sketch.extrude(-data['length'])

# 3. Cut the semi-circle from the rectangular prism
result = box.cut(cutout)

# 4. Export to STL
result.val().exportStl("CoT.stl")
