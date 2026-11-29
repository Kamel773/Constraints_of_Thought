import cadquery as cq

# Step 1: Create a sketch of a circle with a diameter of 0.567213 units on the XY plane centered at the origin
base = cq.Workplane("XY").circle(0.567213 / 2)
# Step 2: Extrude the sketched circle upward by 0.5625 units to create the main cylinder
main_cylinder = base.extrude(0.5625)
# Step 3: On the top face of the cylinder, sketch a circle centered at the origin with a diameter of 0.266022 units
# Step 4: Extrude this smaller circle outward by 0.1875 units to form the upper tier
result = main_cylinder.faces("+Z").workplane().circle(0.266022 / 2).extrude(0.1875)

result.val().exportStl("MCTS_with_CoT.stl")