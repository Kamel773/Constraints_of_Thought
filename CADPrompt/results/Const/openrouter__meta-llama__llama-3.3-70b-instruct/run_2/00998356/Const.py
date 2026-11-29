from cadquery import cq

# Step 1: Sketch an isosceles triangle with specified base length and height
triangle = cq.Workplane("XY").moveTo(0, 0).lineTo(0.595715, 0).lineTo(0.595715,0.85714).lineTo(0,0.85714).lineTo(0, 0).close()

# Step 2: Extrude the sketch to form a 3D object
extruded_triangle = triangle.extrude(0.1)

# Step 3: Round the edges of the two bottom corners of the triangle
rounded_triangle = extruded_triangle.fillet(0.094286)

# Step 4: Cut off the top corner of the triangle to create a flat edge
cut_triangle = rounded_triangle.faces("<Z").fillet(0.1).cut(cq.Workplane("XY").moveTo(0.297857, 0.714286).lineTo(0.893143, 0.714286).lineTo(0.893143, 0).lineTo(0.297857,0).close())

# Step 5: Sketch small circular holes near each corner of the triangle
holes = cq.Workplane("XY").moveTo(0.1, 0.1).circle(0.47143).extrude(0.1) + cq.Workplane("XY").moveTo(0.1, 0.8).circle(0.47143).extrude(0.1) + cq.Workplane("XY").moveTo(1.09143, 0.1).circle(0.47143).extrude(0.1) + cq.Workplane("XY").moveTo(1.09143, 0.8).circle(0.47143).extrude(0.1)

# Step 6: Extrude the sketch to a specified height to form the 3D object
extended = cut_triangle.extrude(-0.085714)

# Step 7: Cut a rectangular section from the top flat edge
rectangular_cut = cq.Workplane("XY").moveTo(0.4, 0.6).rect(0.2, 0.2).extrude(-0.085714)
extended = extended.cut(rectangular_cut)

# Step 8: Cut a cylindrical hole near the base center
cylinder_cut = cq.Workplane("XY").moveTo(0.595715, 0.428571).circle(0.47143).extrude(-0.085714)
extended = extended.cut(cylinder_cut)

# Step 9: Rotate and translate the final object to align and position it as required
final_object = extended.rotate((0, 0, 0), (0, 0, 1),45).translate((0, 0, 0))

# Export the final object as an STL file
final_object.val().exportStl("Const.stl")