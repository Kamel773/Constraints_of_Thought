import cadquery as cq

# Dimensions
length = 1.5
width = 0.52105
height = 0.15789
semi_diameter = 1.701232

# Create base prism
prism = cq.Workplane("XY").box(length, width, height)

# Calculate position for the semi-circle cut
# The semi-circle is to be cut from the center of one long face (let's use the positive X face)
# Center the semi-circle on the face: Face center at (length/2, 0, 0)
# The semi-circle's flat edge should align with the bottom edge of the face (z = -height/2)

# Move to the positive X face
cut_sketch = (
    cq.Workplane("XY")
    .transformed(offset=(length/2, 0, 0), rotate=(0,90,0))
    .moveTo(0, -semi_diameter/2)
    .radiusArc((0, semi_diameter/2), -semi_diameter/2)
    .close()
    .extrude(-width, both=True)
)

# Cut the semi-circle from the prism
result = prism.cut(cut_sketch)

result.val().exportStl("MCTS_with_CoT.stl")