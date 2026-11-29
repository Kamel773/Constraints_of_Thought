from cadquery import cq

# Step 1: Sketch a right triangle in the ZX plane with a base of 0.75 units and a height of 0.75 units.
triangle = cq.Workplane('ZX').lineTo(0.75, 0).lineTo(0, 0.75).close()

# Step 2: Extrude the sketched triangle to a thickness of0.03 units to form the triangular prism.
prism = triangle.extrude(0.03)

# Step 3: Translate the extruded triangular prism along the Y-axis to center it.
# Since the triangle is symmetric and has a height of 0.75units, we need to translate it by half of the height
# to center it along the Y-axis. However, since the extrusion is along the Y-axis and we are working
# in the ZX plane initially, our 'height' is actually in the Z-direction. Thus, we should be considering
# the dimension in the direction perpendicular to the ZX plane for centering, which is the 'thickness'
# of the extruded prism, not the height of the triangle. Given the thickness (extrusion distance) is 03 units,
# we translate by half of this thickness to center the prism.
centered_prism = prism.translate(cq.Vector(0, -0.015, 0))

# Step 4: Align the centered triangular prism with the global coordinate system to finalize its position and orientation.
# Since we've already worked in the ZX plane and then translated along the Y-axis, our object is
# aligned with the global coordinate system by default in terms of orientation. Thus, no additional
# alignment operations are needed beyond the translation already performed.

# Export the final result as an STL file
result = centered_prism.val().exportStl('MCTS.stl')