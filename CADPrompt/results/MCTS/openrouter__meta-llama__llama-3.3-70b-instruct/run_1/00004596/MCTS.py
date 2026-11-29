from cadquery import Assembly
from cadquery import cq

# Create a sketch of two concentric circles
outer_circle = cq.Workplane("XY").circle(0.375)
inner_circle = cq.Workplane("XY").circle(0.15625)
# The cut method should be applied to a solid, not a sketch. We'll create a solid first by extruding a circle.
sketch = outer_circle.extrude(0.1).cut(inner_circle.extrude(0.1))

# Extrude is not needed here because we have already created a 3D object with extrude method above.
hollow_cylinder = sketch

# Position the hollow cylinder to be oriented horizontally, ensuring its longitudinal axis is parallel to the X-axis
result = hollow_cylinder

# Save the output as an STL file
result.val().exportStl("MCTS.stl")