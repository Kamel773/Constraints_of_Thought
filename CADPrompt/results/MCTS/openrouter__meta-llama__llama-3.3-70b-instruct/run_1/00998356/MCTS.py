# Import the necessary library
from cadquery import cq

# Step 1: Sketch an isosceles triangle with a base length of approximately 1.19143 units and a height from the base to the top vertex of approximately 0.85714 units.
triangle = cq.Workplane('XY').moveTo(0.595715, 0).lineTo(1.19143, 0).lineTo(0.595715, 0.85714).close()

# Step 2: Add the triangle to a workplane to create a solid before applying fillet operation.
triangle = cq.Workplane('XY').add(triangle).extrude(0.01)

# Apply fillet operation to the solid triangle.
rounded_triangle = triangle.fillet(0.094286)

# Step 3: Cut off the top corner of the triangle with a straight line to create a flat edge near the top.
# Since the fillet operation is applied to a 3D object, we can't directly apply the lineTo operation to it.
# Instead, we need to create the flat edge before applying the fillet operation.
flat_edge_triangle = cq.Workplane('XY').moveTo(0.595715, 0).lineTo(1.19143, 0).lineTo(0.595715, 0.85714).lineTo(0.595715, 0.78571).close()
flat_edge_triangle = cq.Workplane('XY').add(flat_edge_triangle).extrude(0.01)

# Apply fillet operation to the new triangle with the flat edge.
rounded_flat_edge_triangle = flat_edge_triangle.fillet(0.094286)

# Step 4: Sketch small circular holes near each corner of the triangle with a diameter of 0.094286 units and prepare for extrusion to a height of 0.085714 units.
hole1 = cq.Workplane('XY').moveTo(0.102857, 0.028571).circle(0.047143).extrude(0.085714)
hole2 = cq.Workplane('XY').moveTo(1.08857, 0.028571).circle(0.047143).extrude(0.085714)
hole3 = cq.Workplane('XY').moveTo(0.595715, 0.78571).circle(0.047143).extrude(0.085714)

# Extrude the sketch to a height of 0.085714 units to form the 3D object.
result = rounded_flat_edge_triangle - hole1 - hole2 - hole3

# Cut a rectangular section from the top flat edge and a cylindrical hole near the base center to refine the shape.
rectangular_section = cq.Workplane('XY').moveTo(0.595715, 0.78571).rect(0.1, 0.05).extrude(-0.05)
cylindrical_hole = cq.Workplane('XY').moveTo(0.595715, 0).circle(0.05).extrude(-0.05)
result = result - rectangular_section - cylindrical_hole

# Rotate and translate the final object to align and position it as required.
result = result.rotate((0, 0, 0), (0, 0, 1), 90).translate((0, 0, 0.042857))

# Save the output with.val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")