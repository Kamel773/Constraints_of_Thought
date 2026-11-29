from cadquery import cq

# Step 1: Create a rectangular prism with specified dimensions
prism = cq.Workplane("XY").rect(1.0, 0.1).extrude(1.25)

# Step 2: Extrude the rectangle slightly
extruded_prism = prism.faces("<Z").workplane().rect(1.0, 0.1).extrude(0.25)

# Step 3: Create a rectangular hole with specified dimensions
hole = cq.Workplane("XY").rect(0.5, 0.1).extrude(0.075)

# Step 4: Position the hole centered horizontally and close to the bottom of the prism
positioned_hole = hole.translate((0.25, 0, 0.25))

# Step 5: Subtract the hole from the extruded prism and translate the entire structure
result = extruded_prism.cut(positioned_hole).translate((0.5, 0.5, 0.75))

# Step 6: Save the result as an STL file
result.val().exportStl("Const.stl")