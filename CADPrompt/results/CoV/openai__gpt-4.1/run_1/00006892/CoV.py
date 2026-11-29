import cadquery as cq

length = 1.5
width = 0.52105
height = 0.15789
semicircle_diam = 1.701232

# Create the base box
base = cq.Workplane('XY').box(length, width, height)

# Create a semicircular sketch on the YZ plane at the correct position
top_center_y = height / 2  # Top face Y position

semicircle_sketch = (
    cq.Workplane('YZ')
    .center(0, top_center_y)
    .radiusArc((semicircle_diam/2, 0), semicircle_diam/2)
    .lineTo(-semicircle_diam/2, 0)
    .close()
)

# Extrude the semicircular sketch along the width of the box to make a cutting object
semicircle_cut = semicircle_sketch.extrude(width, both=False)

# Cut the semicircular protrusion from the base
result = base.cut(semicircle_cut)

# Export to STL
result.val().exportStl("CoV.stl")