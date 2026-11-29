from cadquery import cq

# Step 1: Create a sketch of a minor sector of a circle with a radius of 0.18 units on the XZ plane
sketch_1 = cq.Sketch('XZ')
arc_1 = sketch_1.arc((0, 0), 0.18, (0, 90))

# Step 2: Extrude the sketch along a path defined by a rectangle with dimensions 0.0075 by 0.750037 units, centered at (-0.375, 0) on the XY plane
rect = cq.Workplane('XY').rect(0.0075, 0.750037).center((-0.375, 0))
path = rect.edges().fillet(0.001)
extrude_1 = sketch_1.extrude(path)

# Step 3: Create a sketch of another sector, centered at the same point, but with a marginally smaller radius of 0.18 units
sketch_2 = cq.Sketch('XZ')
arc_2 = sketch_2.arc((0, 0), 0.18, (0, 90))

# Step 4: Negatively extrude the second sketch through the original object to cut out the inside
extrude_2 = sketch_2.extrude(path)
cut_out = extrude_1.cut(extrude_2)

# Step 5: Translate the final object to (0.180047, -0.375015, 0)
translated = cut_out.translate((0.180047, -0.375015, 0))

# Step 6: Rotate the final object 180 degrees around the Z-axis
final_object = translated.rotate((0,0, 1), 180)

# Export the final object as an STL file
final_object.val().exportStl('Const.stl')