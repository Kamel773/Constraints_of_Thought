import cadquery as cq
# Step 1: Create a sketch of a square with rounded corners
outer_square = cq.Workplane("XY").rect(1.5, 1.5).fillet(0.157235)
# Step 2: Extrude the base sketch to a height of 0.655147 units
extruded_object = outer_square.extrude(0.655147)
# Step 3: Sketch another square centered at the same point as the original square
inner_square = cq.Workplane("XY").rect(1.44759, 1.44759).fillet(0.13103)
# Step 4: Negatively extrude the inner square sketch by 0.655147 units
result = extruded_object.faces("<Z").workplane().add(inner_square).cutBlind(-0.655147)
# Translate the object vertically by half the height of the extrusion
t = 0.655147 / 2
result = result.translate((0, 0, -t))
result.val().exportStl("MCTS_with_CoT.stl")