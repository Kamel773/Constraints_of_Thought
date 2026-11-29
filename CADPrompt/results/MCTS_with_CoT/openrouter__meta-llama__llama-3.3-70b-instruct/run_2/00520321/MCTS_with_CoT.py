import cadquery as cq
# Create a rectangular prism
rectangular_prism = cq.Workplane('XY').box(1.23418, 0.617188, 0.75)
# Calculate the spacing between the cylinders
spacing = 1.23418 - 2 * 0.380469 / 2 - 2 * 0.118359
# Create two short cylinders
cylinder1 = cq.Workplane('XY').circle(0.380469 / 2).extrude(0.140625)
# Position the first cylinder at the center of the rectangular prism's bottom surface
positioned_cylinder1 = cylinder1.translate((spacing / 2 + 0.118359, 0, 0))
# Position the second cylinder at the center of the rectangular prism's bottom surface, spaced apart from the first cylinder
positioned_cylinder2 = cylinder1.translate((-spacing / 2 - 0.118359, 0, 0))
# Combine the rectangular prism and the two cylinders into a single solid object using a Boolean union operation
result = rectangular_prism.union(positioned_cylinder1).union(positioned_cylinder2)
# Export the final solid using .val().exportStl()
result.val().exportStl("MCTS_with_CoT.stl")