import cadquery as cq

# Triangle parameters
base = 0.150756
height = 1.5
extrude_height = 0.188445

# The isosceles triangle with base nearly 0.150756 and height 1.5.
# Place the base symmetrically about the Y axis.
# Two base angles close to 90 degrees implies a very 'tall' or 'narrow' triangle.
# Vertex coordinates:
# Base left:  (-base/2, 0)
# Base right: (base/2, 0)
# Top:        (0, height)

triangle_pts = [
    (-base/2, 0),
    (base/2, 0),
    (0, height)
]

result = (
    cq.Workplane("XY")
      .polyline(triangle_pts)
      .close()
      .extrude(extrude_height)
)

# Export as STL
result.val().exportStl("CoT.stl")